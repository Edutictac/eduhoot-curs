#!/usr/bin/env python3
"""Genera la web estàtica del curs obert d'EduHoot a partir de contenido/mN.{va,es}.md.

Ús:
  python3 build.py            genera build/web/ (va/, es/, imatges/, estil.css, index.html)
  python3 build.py --check    només comprova: paritat VA/ES, imatges, vídeos i autoavaluacions

La web usa enllaços relatius, de manera que es pot servir des de qualsevol ruta
(per exemple, eduhoot.edutictac.es/curs/). Requisit: pandoc.

Marques dels mòduls (vegeu AGENTS.md):
  <!-- @presentacio -->, <!-- @practica -->, <!-- @autoavaluacio -->   blocs de la pàgina
  <!--video-N.N-->           vídeo de PeerTube (web/videos.json)
  <!--autoavaluacio-mN-->    qüestionari d'autoavaluació d'EduHoot (web/autoavaluacions.json)
Mentre un vídeo o una autoavaluació no tinga identificador, la pàgina mostra un avís «en preparació».
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CONTINGUT = BASE / "contenido"
IMATGES = BASE / "imatges"
WEB = BASE / "web"
EIX = BASE / "build" / "web"
LLENGUES = ("va", "es")
MODULS = [f"m{i}" for i in range(7)]

PEERTUBE = "https://videos.edutictac.es"
EDUHOOT = "https://eduhoot.edutictac.es"
REPO = "https://github.com/Edutictac/eduhoot-curs"

TEXT = {
    "va": {
        "lang": "ca-ES-valencia",
        "curs": "Curs obert d'EduHoot",
        "subtitol": "Qüestionaris en joc per a l'aula, de la primera partida a Aules",
        "intro": "Un curs obert i gratuït per al professorat: sense inscripció, sense dates i al teu ritme. "
                 "Set mòduls amb apunts, captures, vídeos, pràctiques i un qüestionari d'autoavaluació en cada mòdul.",
        "comenca": "Comença pel mòdul 0",
        "moduls": "Mòduls",
        "inici": "Inici del curs",
        "en_pagina": "En esta pàgina",
        "anterior": "Anterior",
        "seguent": "Següent",
        "practica": "Pràctica",
        "autoavaluacio": "Autoavaluació",
        "video_prep": "Vídeo en preparació. Mentrestant, els apunts i les captures expliquen els mateixos passos.",
        "video": "Vídeo",
        "video_obri": "Obri el vídeo en PeerTube",
        "auto_prep": "El qüestionari d'autoavaluació estarà disponible pròximament.",
        "auto_fes": "Fes l'autoavaluació en EduHoot",
        "auto_nota": "S'obri en el mode individual d'EduHoot, en una pestanya nova. No cal compte i no es guarda cap nota.",
        "amplia": "Fes clic per a ampliar la imatge",
        "captura_prep": "Captura en preparació",
        "llengua": "Castellano",
        "llengua_titol": "Ver este curso en castellano",
        "llicencia": "Contingut amb llicència <a href=\"https://creativecommons.org/licenses/by-sa/4.0/deed.ca\">CC BY-SA 4.0</a>. "
                     "EduHoot és programari lliure amb llicència AGPL-3.0. "
                     f"<a href=\"{REPO}\">Fonts del curs</a> · <a href=\"{EDUHOOT}\">EduHoot</a>",
        "salta": "Salta al contingut",
        "novetats": "Novetats",
        "novetats_veure": "Què hi ha de nou en el curs",
    },
    "es": {
        "lang": "es",
        "curs": "Curso abierto de EduHoot",
        "subtitol": "Cuestionarios en juego para el aula, de la primera partida a Aules",
        "intro": "Un curso abierto y gratuito para el profesorado: sin inscripción, sin fechas y a tu ritmo. "
                 "Siete módulos con apuntes, capturas, vídeos, prácticas y un cuestionario de autoevaluación en cada módulo.",
        "comenca": "Empieza por el módulo 0",
        "moduls": "Módulos",
        "inici": "Inicio del curso",
        "en_pagina": "En esta página",
        "anterior": "Anterior",
        "seguent": "Siguiente",
        "practica": "Práctica",
        "autoavaluacio": "Autoevaluación",
        "video_prep": "Vídeo en preparación. Mientras tanto, los apuntes y las capturas explican los mismos pasos.",
        "video": "Vídeo",
        "video_obri": "Abre el vídeo en PeerTube",
        "auto_prep": "El cuestionario de autoevaluación estará disponible próximamente.",
        "auto_fes": "Haz la autoevaluación en EduHoot",
        "auto_nota": "Se abre en el modo individual de EduHoot, en una pestaña nueva. No hace falta cuenta y no se guarda ninguna nota.",
        "amplia": "Haz clic para ampliar la imagen",
        "captura_prep": "Captura en preparación",
        "llengua": "Valencià",
        "llengua_titol": "Veure este curs en valencià",
        "llicencia": "Contenido con licencia <a href=\"https://creativecommons.org/licenses/by-sa/4.0/deed.es\">CC BY-SA 4.0</a>. "
                     "EduHoot es software libre con licencia AGPL-3.0. "
                     f"<a href=\"{REPO}\">Fuentes del curso</a> · <a href=\"{EDUHOOT}\">EduHoot</a>",
        "salta": "Saltar al contenido",
        "novetats": "Novedades",
        "novetats_veure": "Qué hay de nuevo en el curso",
    },
}

MARCA_BLOC = re.compile(r"<!--\s*@(presentacio|practica|autoavaluacio)\s*-->")
MARCA_VIDEO = re.compile(r"<!--\s*video-([0-9.]+)\s*-->")
MARCA_AUTO = re.compile(r"<!--\s*autoavaluacio-(m\d)\s*-->")
IMATGE_MD = re.compile(r"!\[[^\]]*\]\((imatges/[^)\s]+)\)")


# ---------------------------------------------------------------- dades

def llig_json(nom):
    f = WEB / nom
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def llig_novetats(lang):
    return (CONTINGUT / f"novetats.{lang}.md").read_text(encoding="utf-8")


def llig_modul(m, lang):
    return (CONTINGUT / f"{m}.{lang}.md").read_text(encoding="utf-8")


def titol_i_durada(md):
    t = re.search(r"^# (.+)$", md, flags=re.M)
    d = re.search(r"^# .+\n+\*\*(.+?)\*\*", md, flags=re.M)
    return (t.group(1).strip() if t else ""), (d.group(1).strip() if d else "")


def text_pla(h):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h))).strip()


# ---------------------------------------------------------------- conversió

def pandoc(md):
    r = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"],
                       input=md, capture_output=True, text=True, check=True)
    return r.stdout


def blocs(md):
    """Partix el Markdown per les marques de bloc: [(tipus, md), …]."""
    parts, tipus, pos = [], "presentacio", 0
    for m in MARCA_BLOC.finditer(md):
        if md[pos:m.start()].strip():
            parts.append((tipus, md[pos:m.start()]))
        tipus, pos = m.group(1), m.end()
    if md[pos:].strip():
        parts.append((tipus, md[pos:]))
    return parts


def video_html(clau, lang, videos):
    v = videos.get(clau, {})
    uuid = v.get(lang) or v.get("va")
    t = TEXT[lang]
    if not uuid:
        return (f'<div class="avis-prep" role="note"><span class="ico" aria-hidden="true">🎬</span>'
                f'<p><strong>{t["video"]} {clau}.</strong> {t["video_prep"]}</p></div>')
    titol = html.escape(v.get(f"titol_{lang}") or v.get("titol_va") or f'{t["video"]} {clau}')
    # PeerTube guarda els subtítols en valencià amb el codi «ca»; la pàgina ES usa el vídeo VA mentre no n'hi haja en ES
    sub = "es" if (lang == "es" and v.get("es")) else "ca"
    return (f'<figure class="video"><div class="marc-video">'
            f'<iframe title="{titol}" src="{PEERTUBE}/videos/embed/{uuid}?subtitle={sub}&amp;warningTitle=0&amp;peertubeLink=0" '
            f'allowfullscreen sandbox="allow-same-origin allow-scripts allow-popups allow-forms" loading="lazy"></iframe></div>'
            f'<figcaption>{titol} · <a href="{PEERTUBE}/w/{uuid}">{t["video_obri"]}</a></figcaption></figure>')


def auto_html(m, lang, autos):
    a = autos.get(m, {})
    qid = a.get(lang) or a.get("va")
    t = TEXT[lang]
    if not qid:
        return f'<div class="avis-prep" role="note"><span class="ico" aria-hidden="true">📝</span><p>{t["auto_prep"]}</p></div>'
    url = f"{EDUHOOT}/solo/?id={qid}&amp;lang={lang}"
    return (f'<p class="boto-auto"><a class="boto" href="{url}" target="_blank" rel="noopener">{t["auto_fes"]} ↗</a></p>'
            f'<p class="nota">{t["auto_nota"]}</p>')


def postprocessa(h, m, lang, videos, autos):
    h = MARCA_VIDEO.sub(lambda x: video_html(x.group(1), lang, videos), h)
    h = MARCA_AUTO.sub(lambda x: auto_html(x.group(1), lang, autos), h)
    # Imatges: des de va/ o es/ s'arriba a ../imatges/; s'obrin en gran en fer clic.
    amplia = html.escape(TEXT[lang]["amplia"])

    def img(x):
        attrs = x.group(1).replace('src="imatges/', 'src="../imatges/')
        src = re.search(r'src="([^"]+)"', attrs).group(1)
        if not (BASE / src.replace("../", "", 1)).exists():
            alt = re.search(r'alt="([^"]*)"', attrs)
            return (f'<div class="avis-prep" role="note"><span class="ico" aria-hidden="true">🖼️</span>'
                    f'<p><strong>{TEXT[lang]["captura_prep"]}.</strong> {alt.group(1) if alt else ""}</p></div>')
        return f'<a class="captura" href="{src}" title="{amplia}"><img loading="lazy" {attrs.strip()}></a>'
    h = re.sub(r"<img\s([^>]*?)\s*/?>", img, h)
    # Taules amb desplaçament horitzontal en pantalles estretes
    h = re.sub(r"(<table.*?</table>)", r'<div class="taula">\1</div>', h, flags=re.S)
    # Enllaços externs en pestanya nova
    h = re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', h)
    return h


def index_pagina(cos, lang):
    ent = re.findall(r'<h3 id="([^"]+)"[^>]*>(.*?)</h3>', cos, flags=re.S)
    if len(ent) < 3:
        return ""
    li = "".join(f'<li><a href="#{i}">{html.escape(text_pla(t))}</a></li>' for i, t in ent)
    return f'<nav class="index" aria-label="{TEXT[lang]["en_pagina"]}"><h2>{TEXT[lang]["en_pagina"]}</h2><ul>{li}</ul></nav>'


# ---------------------------------------------------------------- pàgines

def capcalera(lang, titol, altra):
    t = TEXT[lang]
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titol)}</title>
<link rel="stylesheet" href="../estil.css">
<link rel="alternate" hreflang="{TEXT['es' if lang == 'va' else 'va']['lang']}" href="{altra}">
</head>
<body>
<a class="salta" href="#contingut">{t['salta']}</a>
<header class="barra">
  <a class="marca" href="index.html"><span class="logo" aria-hidden="true">▶</span> {t['curs']}</a>
  <span class="accions"><a class="enllac-novetats" href="novetats.html">{t['novetats']}</a>
  <a class="llengua" href="{altra}" hreflang="{TEXT['es' if lang == 'va' else 'va']['lang']}" title="{t['llengua_titol']}">{t['llengua']}</a></span>
</header>
"""


def peu(lang):
    return f'<footer class="peu"><p>{TEXT[lang]["llicencia"]}</p></footer>\n</body>\n</html>\n'


def menu_moduls(lang, actual, info):
    li = []
    for m in MODULS:
        tit, _ = info[(m, lang)]
        cls = ' aria-current="page"' if m == actual else ""
        li.append(f'<li><a href="{m}.html"{cls}>{html.escape(tit)}</a></li>')
    return f'<nav class="moduls" aria-label="{TEXT[lang]["moduls"]}"><h2>{TEXT[lang]["moduls"]}</h2><ol>{"".join(li)}</ol></nav>'


def pagina_modul(m, lang, info, videos, autos):
    t = TEXT[lang]
    md = llig_modul(m, lang)
    tit, _ = info[(m, lang)]
    seccions = []
    for tipus, tros in blocs(md):
        cos = postprocessa(pandoc(tros), m, lang, videos, autos)
        seccions.append(f'<section class="bloc bloc-{tipus}">{cos}</section>')
    cos = "\n".join(seccions)
    # L'índex va darrere del títol, la durada i el paràgraf d'entrada (primer bloc)
    idx = index_pagina(cos, lang)
    if idx:
        cos = re.sub(r"(</h1>\s*(?:<p>.*?</p>\s*){0,2})", lambda x: x.group(1) + idx, cos, count=1, flags=re.S)
    i = MODULS.index(m)
    nav = ['<nav class="passos">']
    if i > 0:
        p = MODULS[i - 1]
        nav.append(f'<a class="ant" href="{p}.html"><span>← {t["anterior"]}</span>{html.escape(info[(p, lang)][0])}</a>')
    if i < len(MODULS) - 1:
        s = MODULS[i + 1]
        nav.append(f'<a class="seg" href="{s}.html"><span>{t["seguent"]} →</span>{html.escape(info[(s, lang)][0])}</a>')
    nav.append("</nav>")
    altra = f"../{'es' if lang == 'va' else 'va'}/{m}.html"
    return (capcalera(lang, f"{tit} · {t['curs']}", altra)
            + f'<div class="pagina"><aside class="lateral">{menu_moduls(lang, m, info)}</aside>'
            + f'<main id="contingut" class="contingut">{cos}{"".join(nav)}</main></div>\n'
            + peu(lang))


def portada(lang, info):
    t = TEXT[lang]
    targetes = []
    for m in MODULS:
        tit, dur = info[(m, lang)]
        num, _, nom = tit.partition(" · ")
        targetes.append(f'<li><a class="targeta" href="{m}.html"><span class="num">{html.escape(num)}</span>'
                        f'<strong>{html.escape(nom or tit)}</strong><span class="durada">{html.escape(dur)}</span></a></li>')
    altra = f"../{'es' if lang == 'va' else 'va'}/index.html"
    return (capcalera(lang, t["curs"], altra)
            + f'<main id="contingut" class="portada"><section class="heroi"><h1>{t["curs"]}</h1>'
            + f'<p class="subtitol">{t["subtitol"]}</p><p>{t["intro"]}</p>'
            + f'<p><a class="boto" href="m0.html">{t["comenca"]} →</a></p>'
            + f'<p class="novetats-portada"><a href="novetats.html">{t["novetats_veure"]} →</a></p></section>'
            + f'<section><h2>{t["moduls"]}</h2><ol class="targetes">{"".join(targetes)}</ol></section></main>\n'
            + peu(lang))


ARREL = """<!DOCTYPE html>
<html lang="ca-ES-valencia">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Curs obert d'EduHoot · Curso abierto de EduHoot</title>
<link rel="stylesheet" href="estil.css">
<script>
  (function () {
    var l = (navigator.languages && navigator.languages[0]) || navigator.language || "";
    location.replace(/^es\\b/i.test(l) ? "es/index.html" : "va/index.html");
  })();
</script>
</head>
<body>
<main class="portada"><section class="heroi">
<h1>Curs obert d'EduHoot · Curso abierto de EduHoot</h1>
<p><a class="boto" href="va/index.html" hreflang="ca-ES-valencia">Valencià</a>
<a class="boto" href="es/index.html" hreflang="es">Castellano</a></p>
</section></main>
</body>
</html>
"""


# ---------------------------------------------------------------- comprovació

def comprova():
    errors, avisos = [], []
    videos, autos = llig_json("videos.json"), llig_json("autoavaluacions.json")
    for m in MODULS:
        md = {lang: llig_modul(m, lang) for lang in LLENGUES}
        for nom, rx in (("blocs", MARCA_BLOC), ("vídeos", MARCA_VIDEO), ("autoavaluacions", MARCA_AUTO), ("imatges", IMATGE_MD)):
            va, es = [x.group(0) if nom == "blocs" else x.group(1) for x in rx.finditer(md["va"])], \
                     [x.group(0) if nom == "blocs" else x.group(1) for x in rx.finditer(md["es"])]
            if va != es:
                errors.append(f"{m}: {nom} diferents entre VA i ES: {va} ≠ {es}")
        for nivell in ("# ", "### "):
            nva = len(re.findall(rf"^{nivell}", md["va"], flags=re.M))
            nes = len(re.findall(rf"^{nivell}", md["es"], flags=re.M))
            if nva != nes:
                errors.append(f"{m}: nombre de títols «{nivell.strip()}» diferent (VA {nva}, ES {nes})")
        for lang in LLENGUES:
            for img in IMATGE_MD.findall(md[lang]):
                if not (BASE / img).exists():
                    avisos.append(f"{m}.{lang}: falta la imatge {img}")
            for v in MARCA_VIDEO.findall(md[lang]):
                if lang == "va" and not (videos.get(v) or {}).get("va"):
                    avisos.append(f"{m}: vídeo {v} sense identificador de PeerTube (es mostra «en preparació»)")
            for a in MARCA_AUTO.findall(md[lang]):
                if lang == "va" and not (autos.get(a) or {}).get("va"):
                    avisos.append(f"{m}: autoavaluació {a} sense qüestionari (es mostra «en preparació»)")
    nov = {lang: llig_novetats(lang) for lang in LLENGUES}
    for nivell in ("# ", "## "):
        nva, nes = (len(re.findall(rf"^{nivell}", nov[l], flags=re.M)) for l in LLENGUES)
        if nva != nes:
            errors.append(f"novetats: nombre de títols «{nivell.strip()}» diferent (VA {nva}, ES {nes})")
    for e in errors:
        print("ERROR:", e)
    for a in sorted(set(avisos)):
        print("avís:", a)
    print(f"{len(errors)} errors, {len(set(avisos))} avisos")
    return not errors


def pagina_novetats(lang, info, videos, autos):
    t = TEXT[lang]
    cos = postprocessa(pandoc(llig_novetats(lang)), "novetats", lang, videos, autos)
    altra = f"../{'es' if lang == 'va' else 'va'}/novetats.html"
    return (capcalera(lang, f"{t['novetats']} · {t['curs']}", altra)
            + f'<div class="pagina"><aside class="lateral">{menu_moduls(lang, None, info)}</aside>'
            + f'<main id="contingut" class="contingut novetats">{cos}</main></div>\n'
            + peu(lang))


# ---------------------------------------------------------------- principal

def genera():
    videos, autos = llig_json("videos.json"), llig_json("autoavaluacions.json")
    info = {(m, lang): titol_i_durada(llig_modul(m, lang)) for m in MODULS for lang in LLENGUES}
    if EIX.exists():
        shutil.rmtree(EIX)
    for lang in LLENGUES:
        (EIX / lang).mkdir(parents=True)
        (EIX / lang / "index.html").write_text(portada(lang, info), encoding="utf-8")
        for m in MODULS:
            (EIX / lang / f"{m}.html").write_text(pagina_modul(m, lang, info, videos, autos), encoding="utf-8")
        (EIX / lang / "novetats.html").write_text(pagina_novetats(lang, info, videos, autos), encoding="utf-8")
    shutil.copytree(IMATGES, EIX / "imatges")
    shutil.copy(WEB / "estil.css", EIX / "estil.css")
    (EIX / "index.html").write_text(ARREL, encoding="utf-8")
    n = sum(1 for _ in EIX.rglob("*.html"))
    print(f"web generada en {EIX.relative_to(BASE)}: {n} pàgines HTML")


if __name__ == "__main__":
    ok = comprova()
    if "--check" in sys.argv:
        sys.exit(0 if ok else 1)
    if not ok:
        sys.exit("hi ha errors de paritat: corregix-los abans de generar la web")
    genera()
