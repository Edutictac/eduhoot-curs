#!/usr/bin/env python3
"""Grava un vídeo tutorial (web) seguint un guió JSON, amb veu sintètica.

Ús: grava_video.py <sessió> <guio.json> <eixida.mp4>

  sessió      estat.json de Playwright (cookies; esborrar-lo en acabar),
              buit.json = {"cookies":[],"origins":[]} per a webs públiques, o
              cdp:http://127.0.0.1:9333 per a usar la sessió del Chromium del VNC
              (es crea un context nou al mateix navegador amb les seues cookies;
              el navegador i les seues pestanyes no es toquen)
  guio.json   {
    "veu": {"motor": "matxa", "veu": 6}          # o {"motor": "piper", "veu": 1}
    "viewport": [1280, 720],                       # més gran (p. ex. 1600×900 per a Notebook):
                                                   # es grava així i s'escala a 1280×720
    "locale": "ca-ES",                             # opcional: idioma (capçalera i navigator)
    "blur": ["#wp-admin-bar-my-account", ...],     # CSS difuminat en totes les pàgines
    "hide": [...],
    "privacitat_js": "() => {...}",                # opcional: JS que s'executa cada 400 ms
                                                   # (amaga xats propis, canvia el nom…)
    "portada": {"titol": "...", "subtitol": "..."},
    "final":   {"titol": "...", "subtitol": "..."},
    "blocs": [ {"text": "Frase 1. Frase 2.",
                "passos": [ {"at": 0, "goto": URL}, {"at": 1, "click": SEL}, ... ]} ]
  }

Cada bloc es locuta sencer, tallat en frases (també pels dos punts); abans de
cada frase es mostra el subtítol i s'executen els passos amb "at": N (número de
frase) o "at": "tros del text" (recomanat: no depén de com es tallen les frases). Passos: goto (until; espera: selector que ha d'aparéixer, si no recarrega), click, move, mark (llista), unmark,
fill (sel, text: s'escriu lletra a lletra i el camp rep la classe __ok, útil per a
difuminar «sel:not(.__ok)» fins que té dades fictícies), type, press, scroll,
eval (sel, js), js, wait (ms), entenc (tanca l'avís de privacitat si hi és),
espera_sel ({"sel", "max", "text", "si_no": SEL a prémer si no apareix}: espera que aparega un element, p. ex. un
test generat), espera_resposta (espera que la IA acabe: no hi ha botó d'aturar i el text
no creix; "max" segons, "text" subtítol mentrestant), roda (desplaça amb la roda
del ratolí N píxels), targeta ({"titol", "punts": [...]}: pantalla de resum; per a mostrar els punts
d'un en un, repetir-la amb més punts), zoom (sel, "factor": 1.6: amplia
l'element com una lupa; "zoom": "" el torna a la mida normal; un click també).
"cursor": false amaga el cursor simulat (útil en diapositives narrades).
"musica": true posa la cortineta (../musica/chill-lofi-*, CC0) a l'inici, damunt de la portada, i al
final, quan acaba la veu; o {"inici": fitxer, "final": fitxer} per a una altra música (CC0, CC BY o BY-NC-SA).
Números: amb la veu Matxa, les xifres, dates (25-01-2027), hores, ordinals (2n) i 30 % es diuen en paraules
(valencià); els subtítols conserven les xifres. "veu": {"numeros": false} ho desactiva.
"puja": {"clic": SEL, "fitxer": ruta}: prem SEL (p. ex. «Puja imatges i fitxers») i adjunta el fitxer real.
"neteja": passos que s'executen després, fora del vídeo (p. ex. tornar l'editor
a l'estat original).

Pronúncia: ../pronuncia.json ({"ca": {"Copilot": "Copàilot"}, "es": {…}}) i "pronuncia" del guió:
la veu llig la grafia adaptada; els subtítols i els "at" conserven la paraula original.

Veu: ~/.local/share/matxa-tts/parla.py (Matxa-TTS per al valencià, ús no comercial;
Piper per al castellà). Resultat: MP4 compatible amb Safari/iPad i PeerTube
(H.264 level 3.1, timebase 1/15360, AAC 48 kHz estèreo) i subtítols .vtt i .srt.
Els subtítols NO es cremen en la imatge (són opcionals en el reproductor); "subtitols_cremats": true els cremaria.
"""
import json, subprocess, sys, tempfile, time
from pathlib import Path
from playwright.sync_api import sync_playwright

TTS = Path.home() / ".local/share/matxa-tts"
MUSICA = Path.home() / ".local/share/ai-profiles/claude/caminomedio/skills/videos-tutorial/musica"
PRONUNCIA_F = Path.home() / ".local/share/ai-profiles/claude/caminomedio/skills/videos-tutorial/pronuncia.json"
import os, importlib.util
sys.path.insert(0, str(Path(__file__).resolve().parent))


def durada(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)
PY = TTS / "venv/bin/python"

INIT = r"""
(() => {
  const css = `
  #__cap{position:fixed;left:50%;bottom:26px;transform:translateX(-50%);max-width:86%;
    background:rgba(0,0,0,.78);color:#fff;font:600 max(24px,1.875vw)/1.35 system-ui,sans-serif;padding:10px 18px;
    border-radius:8px;z-index:2147483647;text-align:center;pointer-events:none}
  #__cap:empty{display:none}
  #__cur{position:fixed;width:26px;height:26px;z-index:2147483647;pointer-events:none;
    transition:left .7s ease,top .7s ease;background:no-repeat url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 2l7 19 2.6-7.4L20 11z' fill='%23111' stroke='%23fff' stroke-width='1.6'/%3E%3C/svg%3E")}
  .__mk{position:fixed;border:4px solid #e11;border-radius:6px;z-index:2147483646;pointer-events:none;
    box-shadow:0 0 0 3px rgba(255,255,255,.7)}
  BLURCSS`;
  const add = () => {
    if (document.getElementById('__cap') || !document.body) return;
    const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s);
    const c = document.createElement('div'); c.id = '__cap'; c.textContent = (Date.now() - (+sessionStorage.__capt || 0) < 5000) ? (sessionStorage.__cap || '') : '';
    const k = document.createElement('div'); k.id = '__cur';
    const p = JSON.parse(sessionStorage.__cur || '[640,360]'); k.style.left = p[0]+'px'; k.style.top = p[1]+'px';
    document.body.append(c, k);
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
  const priv = PRIVJS; if (priv) setInterval(() => { try { if (!document.querySelector('[data-targeta]')) priv(); } catch (e) {} }, 400);
  // també en cada canvi del DOM (pàgina nova, xat que es carrega): sense finestra en què es veja el nom real
  if (priv) { let pend = false; const run = () => { pend = false; try { if (!document.querySelector('[data-targeta]')) priv(); } catch (e) {} };
    new MutationObserver(() => { if (!pend) { pend = true; requestAnimationFrame(run); } })
      .observe(document, {childList: true, subtree: true, characterData: true}); }
  window.__setCap = t => { sessionStorage.__cap = t; sessionStorage.__capt = Date.now(); add(); const c = document.getElementById('__cap'); if (c) c.textContent = t; };
  window.__moveCur = (x, y) => { sessionStorage.__cur = JSON.stringify([x, y]); add();
    const k = document.getElementById('__cur'); k.style.left = x+'px'; k.style.top = y+'px'; };
})();
"""

# Targetes (portada, resum, final): capa a pantalla completa feta amb createElement/textContent,
# perquè funcione també en webs amb Trusted Types (Gemini Notebook bloqueja set_content/innerHTML).
MOSTRA = r"""(k) => { document.querySelectorAll('[data-targeta]').forEach(e => e.remove());
  if (!document.body) document.documentElement.appendChild(document.createElement('body'));
  const card = k.tipus === 'card', el = (tag, css, txt) => { const e = document.createElement(tag);
    Object.assign(e.style, css); if (txt !== undefined) e.textContent = txt; return e; };
  const d = el('div', {position: 'fixed', inset: '0', zIndex: '2147483645', display: 'flex', flexDirection: 'column',
    justifyContent: 'center', fontFamily: 'system-ui,sans-serif', boxSizing: 'border-box'});
  d.setAttribute('data-targeta', '');
  Object.assign(d.style, card ? {alignItems: 'center', background: '#0b5c6b', color: '#fff', textAlign: 'center'}
                              : {padding: '0 12%', background: '#f4f8fb', color: '#192150'});
  d.appendChild(el('div', card ? {fontSize: '4.06vw', fontWeight: '700', maxWidth: '80%'}
                               : {fontSize: '3.44vw', fontWeight: '700', marginBottom: '2.2vw'}, k.titol || ''));
  if (card) {
    const s = el('div', {fontSize: '2.19vw', marginTop: '1.9vw', maxWidth: '80%', opacity: '.9'});
    (k.subtitol || '').split(/<br\s*\/?>/i).forEach((x, i) => { if (i) s.appendChild(document.createElement('br'));
      s.appendChild(document.createTextNode(x)); });
    d.appendChild(s);
  } else {
    const o = el('ol', {fontSize: '2.34vw', lineHeight: '1.5', margin: '0'});
    (k.punts || []).forEach(x => o.appendChild(el('li', {}, x)));
    d.appendChild(o);
  }
  document.body.appendChild(d); }"""


def mostra(pg, k, tipus):
    desamplia(pg); marca(pg, [])
    pg.evaluate(MOSTRA, {**k, "tipus": tipus})


ZOOM_RESET = """() => { const z = [...document.querySelectorAll('.__zoom')];
  z.forEach(e => { e.style.transform = ''; e.classList.remove('__zoom');
    setTimeout(() => { e.style.zIndex = e.dataset.z || ''; e.style.boxShadow = e.dataset.s || ''; }, 650); });
  return z.length > 0; }"""

ZOOM_EL = """(e, f) => {
  e.scrollIntoView({block: 'center'});
  const r = e.getBoundingClientRect(), W = innerWidth, H = innerHeight;
  const g = Math.min(f, (W - 40) / r.width, (H - 120) / r.height);
  const cx = r.left + r.width / 2, cy = r.top + r.height / 2;
  const dx = Math.max(20 + r.width * g / 2, Math.min(W - 20 - r.width * g / 2, cx)) - cx;
  const dy = Math.max(20 + r.height * g / 2, Math.min(H - 100 - r.height * g / 2, cy)) - cy;
  e.dataset.z = e.style.zIndex; e.dataset.s = e.style.boxShadow;
  Object.assign(e.style, {transition: 'transform .6s ease', transformOrigin: 'center',
    position: getComputedStyle(e).position === 'static' ? 'relative' : e.style.position,
    zIndex: 2147483000, boxShadow: '0 12px 40px rgba(0,0,0,.35)'});
  if (getComputedStyle(e).backgroundColor === 'rgba(0, 0, 0, 0)') e.style.backgroundColor = '#1c2340';
  e.classList.add('__zoom'); e.style.transform = `translate(${dx}px, ${dy}px) scale(${g})`;
}"""


def desamplia(pg):
    if pg.evaluate(ZOOM_RESET):
        pg.wait_for_timeout(700)


PRONUNCIA = PRONUNCIA_F


def diccionari(veu, extra=None):
    """Paraula → grafia per a la veu (p. ex. Copilot → Copàilot). Els subtítols conserven l'original."""
    llengua = "es" if veu.get("motor") == "piper" else "ca"
    d = json.loads(PRONUNCIA.read_text(encoding="utf-8")).get(llengua, {}) if PRONUNCIA.exists() else {}
    d.update(extra or {})
    return {k: v for k, v in d.items() if not k.startswith("_")}


def aplica_dic(text, dic, invers=False):
    import re
    parells = [(v, k) for k, v in dic.items()] if invers else list(dic.items())
    for a, b in sorted(parells, key=lambda x: -len(x[0])):
        text = re.sub(rf"(?<![\w-]){re.escape(a)}(?![\w-])", b, text)
    return text


# --- Números en paraules per a la veu valenciana (Matxa no llig bé les xifres) ---
# Els subtítols conserven les xifres originals: es recorden els trams convertits i es tornen a posar.
_U = ["zero", "u", "dos", "tres", "quatre", "cinc", "sis", "set", "huit", "nou", "deu", "onze", "dotze",
      "tretze", "catorze", "quinze", "setze", "dèsset", "díhuit", "dènou"]
_D = {2: "vint", 3: "trenta", 4: "quaranta", 5: "cinquanta", 6: "seixanta", 7: "setanta", 8: "huitanta", 9: "noranta"}
_MESOS = ["gener", "febrer", "març", "abril", "maig", "juny", "juliol", "agost", "setembre", "octubre",
          "novembre", "desembre"]
_ORD = {"1r": "primer", "2n": "segon", "3r": "tercer", "4t": "quart", "5é": "cinqué", "6é": "sisé", "1a": "primera",
        "2a": "segona", "3a": "tercera", "4a": "quarta", "5a": "cinquena", "6a": "sisena"}
_DAVANT = {"de", "en", "a", "amb", "per", "fins", "cada", "i", "o", "durant", "sobre", "uns", "unes", "els", "les",
           "només", "sols", "són", "és", "té", "tenen", "fa", "dels", "als", "pels"}


def num_ca(n, un=False):
    """Enter → paraules en valencià. un=True: «un» davant de nom (1 minut), si no «u» (mòdul 1)."""
    if n < 20:
        return "un" if (n == 1 and un) else _U[n]
    if n < 100:
        d, u = divmod(n, 10)
        return _D[d] if u == 0 else _D[d] + ("-i-" if d == 2 else "-") + num_ca(u, un)
    if n < 1000:
        c, r = divmod(n, 100)
        cw = "cent" if c == 1 else _U[c] + "-cents"
        return cw if r == 0 else cw + " " + num_ca(r, un)
    if n < 1000000:
        m, r = divmod(n, 1000)
        mw = "mil" if m == 1 else num_ca(m) + " mil"
        return mw if r == 0 else mw + " " + num_ca(r, un)
    return str(n)


_NUMRE = None


def numeros_ca(text):
    """Torna (text_parlat, trams) amb trams = [(inici, fi, original)] en el text parlat."""
    import re
    global _NUMRE
    if _NUMRE is None:
        _NUMRE = re.compile(
            r"(?P<data>\b(?P<dd>\d{1,2})[-/](?P<mm>\d{1,2})(?:[-/](?P<aa>\d{4}))?\b)"
            r"|(?P<hora>\b(?P<hh>\d{1,2}):(?P<mi>\d{2})\b)"
            r"|(?P<ord>\b(?:1r|2n|3r|4t|[56]é|[1-6]a)\b)"
            r"|(?P<dec>\b(?P<e>\d+),(?P<f>\d+)\b)"
            r"|(?P<num>\b\d{1,6}\b)(?P<unit>\s?(?:%|h|min)\b|\s?%)?")
    out, trams, pos = [], [], 0
    for m in _NUMRE.finditer(text):
        orig = m.group(0)
        if m.group("data"):
            dd, mm = int(m.group("dd")), int(m.group("mm"))
            if not (1 <= dd <= 31 and 1 <= mm <= 12):
                continue
            mes = _MESOS[mm - 1]
            w = num_ca(dd) + (" d'" if mes[0] in "ao" else " de ") + mes
            if m.group("aa"):
                w += " de " + num_ca(int(m.group("aa")))
        elif m.group("hora"):
            w = num_ca(int(m.group("hh"))) + (" i " + num_ca(int(m.group("mi"))) if int(m.group("mi")) else "")
        elif m.group("ord"):
            w = _ORD[orig]
        elif m.group("dec"):
            w = num_ca(int(m.group("e"))) + " coma " + " ".join(num_ca(int(c)) for c in m.group("f")) \
                if len(m.group("f")) > 2 else num_ca(int(m.group("e"))) + " coma " + num_ca(int(m.group("f")))
        else:
            n, unit = int(m.group("num")), (m.group("unit") or "").strip()
            abans = re.findall(r"[\wàèéíòóúïüç·]+", text[:m.start()].lower())[-1:]
            seg = re.match(r"\s([a-zàèéíòóúç]+)", text[m.end():m.end() + 20])
            previ = text[:m.start()].rstrip()[-1:]
            davant_nom = bool(seg) and seg.group(1) not in {"i", "o", "de", "a", "en", "per", "que", "del", "al"} \
                and (not abans or abans[0] in _DAVANT or previ in ",;:.(«—")
            if unit == "%":
                w = num_ca(n) + " per cent"
            elif unit == "h":
                w = ("una hora" if n == 1 else num_ca(n) + " hores")
            elif unit == "min":
                w = ("un minut" if n == 1 else num_ca(n) + " minuts")
            else:
                w = num_ca(n, un=davant_nom)
        out.append(text[pos:m.start()])
        ini = sum(len(x) for x in out)
        out.append(w)
        trams.append((ini, ini + len(w), orig))
        pos = m.end()
    out.append(text[pos:])
    return "".join(out), trams


def subtitol_amb_xifres(frase, parlat, trams, cursor):
    """Torna (frase amb les xifres originals, nou cursor) localitzant la frase en el text parlat."""
    i = parlat.find(frase, cursor)
    if i < 0:
        return frase, cursor
    f = i + len(frase)
    res = frase
    for a, b, orig in sorted((t for t in trams if t[0] >= i and t[1] <= f), reverse=True):
        res = res[:a - i] + orig + res[b - i:]
    return res, f


def locuta(blocs, veu, tmp, dic=None):
    out = []
    dic = dic or {}
    for i, b in enumerate(blocs):
        txt = tmp / f"b{i}.txt"; wav = tmp / f"b{i}.wav"
        import re as _re
        parlat = _re.sub(r"\s+", " ", aplica_dic(b["text"], dic)).strip()
        trams = []
        if veu.get("motor", "matxa") == "matxa" and veu.get("numeros", True):
            parlat, trams = numeros_ca(parlat)
        txt.write_text(parlat, encoding="utf-8")
        if os.environ.get("EDUHOOT_PROVA"):   # mode de prova: sense veu, 0,9 s per frase (per a comprovar els selectors)
            fr = [x.strip() for x in _re.split(r"(?<=[.:?!])\s+", b["text"]) if x.strip()]
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", str(0.9 * len(fr) + 1), str(wav)], check=True)
            out.append((wav, [[x, 0.9 * k, 0.9 * (k + 1)] for k, x in enumerate(fr)]))
            continue
        cmd = [str(PY), str(TTS / "parla.py"), str(txt), str(wav), "--json",
               "--motor", veu.get("motor", "matxa"), "--veu", str(veu.get("veu", 7))]
        if "ritme" in veu:
            cmd += ["--ritme", str(veu["ritme"])]
        subprocess.run(cmd, check=True, capture_output=True)
        fr = json.loads(wav.with_suffix(".json").read_text(encoding="utf-8"))
        subs, cur = [], 0
        for f in fr:
            t, cur = subtitol_amb_xifres(f[0], parlat, trams, cur)
            subs.append([aplica_dic(t, dic, invers=True)] + list(f[1:]))
        out.append((wav, subs))
    return out


def centre(pg, sel):
    loc = pg.locator(sel).first
    loc.scroll_into_view_if_needed(timeout=8000)
    bb = loc.bounding_box()
    return (bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2) if bb else (640, 360)


def mou(pg, sel):
    x, y = centre(pg, sel)
    pg.evaluate("([x,y]) => window.__moveCur(x,y)", [x, y]); pg.wait_for_timeout(800)


def marca(pg, sels):
    pg.evaluate("() => document.querySelectorAll('.__mk').forEach(e => e.remove())")
    for s in sels:
        loc = pg.locator(s).first
        try:
            loc.scroll_into_view_if_needed(timeout=5000)
        except Exception:
            pass
        bb = loc.bounding_box()
        if bb:
            pg.evaluate("""b => { const d=document.createElement('div'); d.className='__mk';
              Object.assign(d.style,{left:(b.x-6)+'px',top:(b.y-6)+'px',width:(b.width+12)+'px',height:(b.height+12)+'px'});
              document.body.appendChild(d); }""", bb)


def pas(pg, p):
    if "goto" in p:
        pg.goto(p["goto"], wait_until=p.get("until", "networkidle"), timeout=60000)
        if "espera" in p:  # selector que ha d'aparéixer; si la pàgina ix en blanc, es recarrega
            for intent in range(3):
                try:
                    pg.locator(p["espera"]).first.wait_for(state="attached", timeout=15000); break
                except Exception:
                    print("  pàgina sense carregar, recarregue…", flush=True)
                    pg.reload(wait_until=p.get("until", "networkidle"), timeout=60000)
    if "entenc" in p:
        b = pg.locator("text=/^\\s*(Entenc|Entiendo)\\s*$/").first
        if b.count() and b.is_visible():
            b.click()
    if "move" in p:
        mou(pg, p["move"])
    if "espera_resposta" in p:
        q = p["espera_resposta"] if isinstance(p["espera_resposta"], dict) else {}
        if q.get("text"):
            pg.evaluate("t => window.__setCap && window.__setCap(t)", q["text"])
        stop = q.get("stop", "button[aria-label*='Atura'], button[aria-label*='Deté'], button[aria-label*='Detener'], "
                              "button[aria-label*='Stop'], button[aria-label*='Deixa de']")
        t0 = time.monotonic(); abans = -1; quiet = 0
        pg.wait_for_timeout(3000)
        while time.monotonic() - t0 < q.get("max", 180):
            ara = pg.evaluate("() => document.body.innerText.length")
            quiet = quiet + 1 if (ara == abans and not pg.locator(stop).count()) else 0
            if quiet >= 2:
                break
            abans = ara; pg.wait_for_timeout(1500)
    if "espera_sel" in p:  # {"sel": CSS, "max": s, "text": subtítol mentrestant}: espera que aparega
        q = p["espera_sel"]
        if q.get("text"):
            pg.evaluate("t => window.__setCap && window.__setCap(t)", q["text"])
        for intent in range(2):
            try:
                pg.locator(q["sel"]).first.wait_for(state="visible", timeout=q.get("max", 180) * 1000)
                break
            except Exception:
                if q.get("si_no") and intent == 0:  # si no apareix, prem este botó i torna a esperar
                    print(f"  {q['sel']} no apareix: prem {q['si_no']}", flush=True)
                    mou(pg, q["si_no"]); pg.locator(q["si_no"]).first.click()
                else:
                    print(f"  avís: no ha aparegut {q['sel']}", flush=True); break
    if "roda" in p:
        marca(pg, []); pg.mouse.move(*p.get("on", [640, 380]))
        for _ in range(6):
            pg.mouse.wheel(0, p["roda"] / 6); pg.wait_for_timeout(120)
        pg.wait_for_timeout(500)
    if "targeta" in p:
        mostra(pg, p["targeta"], "resum")
    if "zoom" in p:
        marca(pg, [])
        desamplia(pg)
        if p["zoom"]:
            pg.locator(p["zoom"]).first.evaluate(ZOOM_EL, p.get("factor", 1.6)); pg.wait_for_timeout(700)
    if "click" in p:
        marca(pg, [])
        desamplia(pg)  # els requadres anteriors no han de quedar penjats en la pantalla nova
        abans = pg.url
        mou(pg, p["click"]); pg.locator(p["click"]).first.click()
        pg.wait_for_timeout(300)
        if pg.url != abans:
            try:
                pg.wait_for_load_state("networkidle", timeout=15000)
            except Exception:
                pass
    if "fill" in p:
        mou(pg, p["fill"]); loc = pg.locator(p["fill"]).first
        loc.evaluate("e => { e.value=''; e.classList.add('__ok'); }")
        loc.type(p["text"], delay=p.get("delay", 45))
    if "type" in p:
        pg.keyboard.type(p["type"], delay=p.get("delay", 45))
    if "press" in p:
        pg.keyboard.press(p["press"])
    if "scroll" in p:
        marca(pg, [])
        pg.locator(p["scroll"]).first.evaluate("e => e.scrollIntoView({behavior:'smooth',block:'center'})")
        pg.wait_for_timeout(900)
    if "puja" in p:   # {"clic": SEL, "fitxer": ruta}: prem SEL i adjunta el fitxer real al selector de fitxers
        q = p["puja"]
        with pg.expect_file_chooser(timeout=15000) as fc:
            pg.locator(q["clic"]).first.click()
        fc.value.set_files(str(Path(q["fitxer"]).expanduser()))
    if "eval" in p:
        pg.locator(p["eval"]).first.evaluate(p["js"])
    if "js" in p and "eval" not in p:
        pg.evaluate(p["js"])
    if "mark" in p:
        marca(pg, p["mark"])
    if "unmark" in p:
        marca(pg, [])
    if "wait" in p:
        pg.wait_for_timeout(p["wait"])


def accepta(d):
    try:
        d.accept()
    except Exception:  # el diàleg ja s'ha tancat sol (p. ex. beforeunload)
        pass


def vtt_temps(s):
    return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"


def main():
    estat, guio_f, eixida = sys.argv[1:4]
    g = json.loads(Path(guio_f).read_text(encoding="utf-8"))
    w, h = g.get("viewport", [1280, 720])
    blur = ",".join(g.get("blur", [])); hide = ",".join(g.get("hide", []))
    css = (f"{blur}{{filter:blur(12px)!important}}" if blur else "") + (f"{hide}{{visibility:hidden!important}}" if hide else "")
    tmp = Path(tempfile.mkdtemp(prefix="video-", dir=Path(eixida).parent))
    print("veu…", flush=True)
    audios = locuta(g["blocs"], g.get("veu", {}), tmp, diccionari(g.get("veu", {}), g.get("pronuncia")))
    linia = []   # (wav, inici_en_wav, fi_en_wav, instant_en_video)
    m = g.get("musica")
    if m is True:
        m = {"inici": MUSICA / "chill-lofi-inici.ogg", "final": MUSICA / "chill-lofi-final.ogg"}
    m = {k: Path(v).expanduser() for k, v in (m or {}).items() if v}
    t_final = None
    with sync_playwright() as p:
        loc = g.get("locale")
        extra = {"locale": loc, "extra_http_headers": {"Accept-Language": f"{loc},{loc.split('-')[0]};q=0.9"}} if loc else {}
        # sessió: fitxers estat.json i/o cdp:URL separats per «+» (es fusionen les cookies i l'emmagatzematge)
        parts = estat.split("+"); cdp = False; b = None; sts = []
        for pt in parts:
            if pt.startswith("cdp:"):
                b = p.chromium.connect_over_cdp(pt[4:]); cdp = True
                sts.append(b.contexts[0].storage_state())   # cookies de la sessió, només en memòria
            else:
                sts.append(json.loads(Path(pt).read_text()))
        if b is None:
            b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--lang=ca-ES"])
        estat = {"cookies": [c for s_ in sts for c in s_.get("cookies", [])], "origins": [o for s_ in sts for o in s_.get("origins", [])]}
        INITJS = INIT.replace("BLURCSS", css + ("" if g.get("cursor", True) else " #__cur{display:none!important}")).replace("PRIVJS", g.get("privacitat_js") or "null")
        ctx = b.new_context(storage_state=estat, viewport={"width": w, "height": h},
                            record_video_dir=str(tmp), record_video_size={"width": w, "height": h}, **extra)
        ctx.add_init_script(INITJS)
        # mòbil gravat (opcional): context a part amb la pantalla de l'alumne
        mob = g.get("mobil"); mpg = None; mctx = None; mob_off = 0.0
        if mob:
            mw, mh = mob.get("viewport", [390, 844]); esc = mob.get("escala", 1.5)
            mctx = b.new_context(locale=loc or "ca-ES", viewport={"width": mw, "height": mh}, device_scale_factor=2,
                                 is_mobile=True, has_touch=True, record_video_dir=str(tmp / "mob"),
                                 record_video_size={"width": mw, "height": mh})
            mctx.add_init_script(INITJS.replace("#__cur{", "#__cur{display:none!important;"))
            mpg = mctx.new_page(); mpg.on("dialog", accepta); mob_off = time.monotonic()
        import eduhoot_helpers as H
        S = H.Estat(b, p, loc or "ca-ES", INITJS, esc_mob=(mob or {}))
        try:
            ctx.grant_permissions(["clipboard-read", "clipboard-write"])   # botó «Copiar» + Ctrl+V
        except Exception:
            pass
        pg = ctx.new_page(); pg.on("dialog", accepta); t0 = time.monotonic(); S.host = pg; S.mob = mpg; S.pas = pas; S.marca = marca
        mob_off = mob_off - t0 if mob else 0.0; trams_mob = []; mob_ini = None
        try:
            if g.get("portada"):
                mostra(pg, g["portada"], "card")
                # amb cortineta, la veu entra quan la música ja s'apaga (fosa final d'1,2 s)
                pg.wait_for_timeout(int(max(3.5, durada(m["inici"]) - 1.2 if m.get("inici") else 0) * 1000))
            for (wav, frases), bloc in zip(audios, g["blocs"]):
                for i, (frase, ini, fi) in enumerate(frases):
                    def toca(x):
                        a = x.get("at", 0)
                        if isinstance(a, str):  # tros de text: primera frase que el conté
                            return i == next((k for k, fr in enumerate(frases) if a.lower() in fr[0].lower()), -1)
                        return a == i
                    for pp in [x for x in bloc.get("passos", []) if toca(x)]:
                        try:
                            if "mobil_mostra" in pp:
                                mob_ini = time.monotonic() - t0
                            elif "mobil_amaga" in pp:
                                if mob_ini is not None: trams_mob.append((mob_ini, time.monotonic() - t0)); mob_ini = None
                            else:
                                pp = H.subst(pp, S)
                                if "py" in pp:
                                    getattr(H, pp["py"])(S, **{k: v for k, v in pp.items() if k not in ("py", "at")})
                                else:
                                    pas(mpg if pp.get("on") == "m" else pg, pp)
                        except Exception as e:
                            print("  avís pas", pp, "→", str(e).splitlines()[0], flush=True)
                    if g.get("subtitols_cremats"):  # per defecte, subtítols només en fitxer (opcionals)
                        pg.evaluate("t => window.__setCap && window.__setCap(t)", frase)
                    ara = time.monotonic() - t0
                    linia.append((str(wav), ini, fi, ara, frase))
                    pg.wait_for_timeout(int((fi - ini + 0.35) * 1000))
                try:
                    pg.evaluate("() => window.__setCap && window.__setCap('')")
                except Exception:
                    pg.wait_for_timeout(2500)
            t_final = time.monotonic() - t0
            sona = durada(m["final"]) + 0.8 if m.get("final") else 0   # temps perquè la cortineta final sone sencera
            if g.get("final"):
                print(f"url final: {pg.url}", flush=True); mostra(pg, g["final"], "card")
                pg.wait_for_timeout(int(max(4, sona) * 1000))
            elif sona:
                pg.wait_for_timeout(int(sona * 1000))
            total = time.monotonic() - t0
            if mob_ini is not None: trams_mob.append((mob_ini, total)); mob_ini = None
        finally:
            video = pg.video.path(); ctx.close()
            mvideo = None
            if mctx:
                mvideo = mpg.video.path(); mctx.close()
            S.tanca()
            if g.get("neteja"):
                c2 = b.new_context(storage_state=estat, **extra); p2 = c2.new_page()
                p2.on("dialog", accepta)
                for pp in g["neteja"]:
                    try:
                        pas(p2, pp)
                    except Exception as e:
                        print("  avís neteja", pp, "→", str(e).splitlines()[0], flush=True)
                c2.close()
            if not cdp:
                b.close()   # amb CDP no es tanca el navegador del VNC
    # Àudio: cada frase al seu instant real del vídeo
    tl = tmp / "linia.json"
    tl.write_text(json.dumps({"total": total, "linia": linia}, ensure_ascii=False), encoding="utf-8")
    pista = tmp / "pista.wav"
    subprocess.run([str(PY), "-c", """
import json, sys, numpy as np, soundfile as sf
d = json.load(open(sys.argv[1])); cache = {}; sr = None
for wav, *_ in d['linia']:
    if wav not in cache: cache[wav], sr = sf.read(wav, dtype='float32')
out = np.zeros(int((d['total'] + 1) * sr), dtype=np.float32)
for wav, ini, fi, at, _ in d['linia']:
    a = cache[wav][int(ini * sr):int(fi * sr)]; s = int(at * sr)
    out[s:s + len(a)] = a[:len(out) - s]
sf.write(sys.argv[2], out, sr)
""", str(tl), str(pista)], check=True)
    # el vídeo de Playwright perd els darrers segons en tancar: es repetix l'últim fotograma perquè la
    # cortineta final sone sencera; -shortest talla a la durada de la pista d'àudio (total + 1 s)
    escala = ["-vf", ("scale=1280:720:flags=lanczos," if w > 1280 else "") + "tpad=stop_mode=clone:stop_duration=10"]   # level 3.1 = 720p màxim
    mfiltre = []
    if mvideo and trams_mob:   # pantalla dividida: docent (esquerra) + mòbil (dreta) en els trams on es mostra el mòbil
        en = "+".join(f"between(t,{a:.2f},{b_:.2f})" for a, b_ in trams_mob)
        fc = (f"[0:v]scale=1280:720:flags=lanczos,tpad=stop_mode=clone:stop_duration=10,split=2[o][d];"
              f"[d]scale=930:-2[ds];color=c=0xdfe7ee:s=1280x720:r=25:d={total + 20:.0f}[bg];[bg][ds]overlay=14:100[b2];"
              f"[2:v]setpts=PTS+{mob_off:.3f}/TB,scale=-2:680,drawbox=x=0:y=0:w=iw:h=ih:color=0x222222:t=6[ph];"
              f"[b2][ph]overlay=962:20:eof_action=pass[pn];[o][pn]overlay=enable='{en}'[v]")
        mfiltre = ["-i", str(mvideo), "-filter_complex", fc, "-map", "[v]", "-map", "1:a"]
        escala = []
    if m:   # cortinetes: inici a 0 s (només si hi ha portada; si no, trepitjaria la veu) i final quan acaba la veu
        ent, flt, n = [], [], 1
        for k, at in (("inici", 0.0 if g.get("portada") else None), ("final", t_final)):
            if m.get(k) and at is not None:
                ent += ["-i", str(m[k])]; n += 1
                flt.append(f"[{n - 1}:a]aresample=48000,adelay={int(at * 1000)}:all=1[m{n}]")
        if n > 1:
            amb = tmp / "pista-musica.wav"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(pista), *ent, "-filter_complex",
                            ";".join(["[0:a]aresample=48000[v]", *flt]) + ";[v]" + "".join(f"[m{i}]" for i in range(2, n + 1))
                            + f"amix=inputs={n}:duration=first:normalize=0", str(amb)], check=True)
            pista = amb
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-i", str(pista), *mfiltre, *escala,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-profile:v", "high", "-level:v", "3.1", "-r", "25", "-video_track_timescale", "15360",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                    "-movflags", "+faststart", "-shortest", eixida], check=True)
    with open(Path(eixida).with_suffix(".vtt"), "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for _, ini, fi, at, frase in linia:
            f.write(f"{vtt_temps(at)} --> {vtt_temps(at + fi - ini)}\n{frase}\n\n")
    with open(Path(eixida).with_suffix(".srt"), "w", encoding="utf-8") as f:   # PeerTube vol SRT
        for n, (_, ini, fi, at, frase) in enumerate(linia, 1):
            f.write(f"{n}\n{vtt_temps(at).replace('.', ',')} --> {vtt_temps(at + fi - ini).replace('.', ',')}\n{frase}\n\n")
    print(f"{eixida} ({total:.0f} s) · subtítols {Path(eixida).with_suffix('.vtt')} i .srt")
    print(f"temporals: {tmp}")


if __name__ == "__main__":
    main()
