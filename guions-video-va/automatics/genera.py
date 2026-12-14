"""Ajudants per a generar els guions JSON dels vídeos del curs d'EduHoot a partir dels guions en Markdown."""
import json, re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GUIONS = AQUI.parent

# Aparença de producció en Stage: domini, QR, número de versió, bàner; noms alienos difuminats en el catàleg
PRIV = r"""() => {
  const st = document.getElementById('__cap_style') || Object.assign(document.createElement('style'), {id:'__cap_style'});
  st.textContent = `[class*=stage-banner],[id*=stage-banner],.env-badge,.env-badge-tint,#stage-badge,#stage-notice,.stage-notice,#library-pagination-fixed,#creator-pager-fixed,.pagination-fixed{display:none!important}
   .game-card:not(:has(a[href*="id=76"])) .game-meta,.game-card:not(:has(a[href*="id=76"])) .tag-wrap{filter:blur(7px)}`;
  if (document.head && !st.parentNode) document.head.appendChild(st);
  if (!document.body) return;
  { const w2=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let m; while((m=w2.nextNode())) if(/stage-20\d\d\.\d\d\.\d\d-\d/.test(m.nodeValue)) m.nodeValue=m.nodeValue.replace(/\s*·?\s*stage-20\d\d\.\d\d\.\d\d-\d/,''); }
  { const w3=document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let m3; while((m3=w3.nextNode())) if(m3.nodeValue.includes('[Prova curs] ')) m3.nodeValue=m3.nodeValue.split('[Prova curs] ').join(''); }
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) if (n.nodeValue.includes('eduhoot-stage.edutictac.es')) n.nodeValue = n.nodeValue.split('eduhoot-stage.edutictac.es').join('eduhoot.edutictac.es');
  document.querySelectorAll('input,textarea').forEach(i => { if (i.value && i.value.includes('eduhoot-stage.edutictac.es')) i.value = i.value.split('eduhoot-stage.edutictac.es').join('eduhoot.edutictac.es'); });
  document.querySelectorAll('img').forEach(i => { if (i.src.includes('qrserver') && i.src.includes('eduhoot-stage')) i.src = i.src.split('eduhoot-stage.edutictac.es').join('eduhoot.edutictac.es'); });
  { const OK = new Set(['1eso','2bat','2eso','3eso','4eso','angles','basica','biologia-geologia','catalan','ciencies-naturals','ciencies-socials','educacio-fisica','eso','espanol','fisica-quimica','geografia-historia','informatica','llengua-castellana','llengua-literatura','llengua-valenciana','matematiques','musica','primaria','secundaria','tecnologia','Tots']);
    document.querySelectorAll('#tag-suggestions button.tag').forEach(b => { const t = b.textContent.trim(); if (!OK.has(t) && !/^Veure/.test(t)) b.style.display = 'none'; }); }
}"""

PRONUNCIA = {"eduhoot.edutictac.es": "eduhoot punt edutictac punt es", "SCORM": "escorm", "CSV": "ce ese ve", "GIFT": "guift", "XML": "ics eme ele", "QR": "cu erra",
             "PIN": "pin", "PDF": "pe de efa", "DOCX": "doc x", "ODT": "o de te", "DUA": "dua", "IA": "i a", "Time Attack": "tàim atac",
             "Copilot": "Còupailot", "LibreOffice": "Libre-Ofis", "Word": "Güord", "Quiz": "quis", "quiz": "quis", "Moodle": "Múdel"}

FINAL = {"titol": "Curs d'EduHoot · CC BY-SA 4.0", "subtitol": "Veu sintètica: Matxa-TTS (BSC · Projecte AINA)"}


def blocs_md(nom):
    """Text de cada bloc (un per cada línia [MOSTRAR]) del guió en Markdown."""
    t = (GUIONS / f"{nom}.md").read_text(encoding="utf-8").split("## Guió", 1)[1]
    blocs, cur = [], []
    for l in t.splitlines():
        if l.startswith("[MOSTRAR"):
            blocs.append(" ".join(cur).strip()); cur = []
        elif l.strip():
            cur.append(l.strip())
    if cur: blocs.append(" ".join(cur).strip())   # text sense [MOSTRAR] final
    return [b for b in blocs if b]


def txt_md(nom):
    t = (GUIONS / f"{nom}.md").read_text(encoding="utf-8").split("## Guió", 1)[1]
    out = [l for l in t.strip().splitlines() if not l.startswith("[MOSTRAR")]
    s = "\n".join(out); s = re.sub(r"\n{3,}", "\n\n", s).strip() + "\n"
    (GUIONS / f"{nom}.txt").write_text(s, encoding="utf-8")


# --- passos ---
def mk(at, sel, espera=800): return [{"at": at, "mark": [sel] if isinstance(sel, str) else sel}, {"at": at, "wait": espera}]
def clic(at, sel, post=900, on=None):
    p = mk(at, sel) if not on else []
    c = {"at": at, "click": sel}
    if on: c["on"] = on
    return p + [c, {"at": at, "wait": post}]
def omple(at, sel, text, post=500):
    return mk(at, sel) + [{"at": at, "fill": sel, "text": text}, {"at": at, "wait": post}]
def zoom(at, sel, f=1.5, espera=1500): return [{"at": at, "zoom": sel, "factor": f}, {"at": at, "wait": espera}]
def unz(at): return [{"at": at, "zoom": ""}]
def vai(at, url, espera, until="load", wait=1500): return [{"at": at, "goto": url, "until": until, "espera": espera}, {"at": at, "wait": wait}]
def js(at, code, wait=300): return [{"at": at, "js": code}, {"at": at, "wait": wait}]
def py(at, fn, **kw): return [{"at": at, "py": fn, **kw}]
def espera(at, sel, mx=30, on=None):
    q = {"at": at, "espera_sel": {"sel": sel, "max": mx}}
    if on: q["on"] = on
    return [q]
def carta(titol, punts=None, subtitol=None):
    return {"titol": titol, **({"subtitol": subtitol} if subtitol else {}), **({"punts": punts} if punts else {})}


def escriu(nom, passos_per_bloc, portada, pronuncia=None, extra=None, musica=True, mobil=False):
    blocs = blocs_md(nom)
    assert len(passos_per_bloc) <= len(blocs), (nom, len(passos_per_bloc), len(blocs))
    g = {"musica": musica, "veu": {"motor": "matxa", "veu": 7}, "viewport": [1280, 720], "locale": "ca-ES", "cursor": True,
         "pronuncia": {**PRONUNCIA, **(pronuncia or {})}, "privacitat_js": PRIV, "blur": [], "hide": [],
         "portada": portada, "final": FINAL,
         "blocs": [{"text": b, "passos": passos_per_bloc[i] if i < len(passos_per_bloc) else []} for i, b in enumerate(blocs)]}
    if mobil: g["mobil"] = {"viewport": [390, 844]}
    g.update(extra or {})
    (AQUI / (re.sub(r"^guio-(\d+(?:-\d+)?)-.*$", r"guio\1-va", nom) + ".json")).write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding="utf-8")
    txt_md(nom)
    print(nom, len(blocs), "blocs")


# Aules: amaga el menú d'usuari, les notificacions i l'índex del curs (es combina amb PRIV)
PRIV_AULES = r"""() => { const amaga = e => e && e.style.setProperty('visibility','hidden','important');
 ['#nav-notification-popover-container','#nav-message-popover-container','.usermenu','.avatars','[data-region=courseindex]','#theme_boost-drawers-courseindex','.popover-region','[data-region=notifications]','[data-region=messages]','.userpicture','.theme-alert, .alert-info.alert-block'].forEach(s => document.querySelectorAll(s).forEach(amaga)); }"""
PRIV_TOT = "() => { try { (%s)(); } catch (e) {} try { (%s)(); } catch (e) {} }" % (PRIV, PRIV_AULES)
