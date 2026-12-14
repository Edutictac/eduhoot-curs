"""Ajudants de gravació per a grava_eduhoot.py: partides amb alumnat fictiu en segon pla,
informe CSV i accions que no es poden expressar com a passos JSON.
La sessió del compte docent i les rutes de fitxers arriben per variables d'entorn
(EDUHOOT_SESSIO, EDUHOOT_FITXERS); en este fitxer no hi ha cap dada interna."""
import csv, html, os, re
from pathlib import Path

BASE = os.environ.get("EDUHOOT_BASE", "https://eduhoot-stage.edutictac.es")


class Estat:
    def __init__(self, b, p, loc, initjs, esc_mob=None):
        self.b, self.p, self.loc, self.initjs = b, p, loc, initjs
        self.host = None; self.mob = None; self.pin = ""; self.fons = []; self.ctxs = []; self.down = {}

    def tanca(self):
        for c in self.ctxs:
            try: c.close()
            except Exception: pass


def subst(pp, S):
    """Substituïx {pin} i {FITXERS} en tots els textos del pas."""
    def f(v):
        if isinstance(v, str):
            return v.replace("{pin}", S.pin).replace("{FITXERS}", os.environ.get("EDUHOOT_FITXERS", "")).replace("{DIAPOS}", os.environ.get("EDUHOOT_DIAPOS", "")).replace("{QUIZ}", os.environ.get("EDUHOOT_QUIZ", "76")).replace("{AULES_GIFT}", os.environ.get("EDUHOOT_AULES_GIFT", "")).replace("{AULES_XML}", os.environ.get("EDUHOOT_AULES_XML", "")).replace("{AULES_CURS}", os.environ.get("EDUHOOT_AULES_CURS", "")).replace("{AULES}", os.environ.get("EDUHOOT_AULES", "")).replace("{codi}", getattr(S, "codi", ""))
        if isinstance(v, dict): return {k: f(x) for k, x in v.items()}
        if isinstance(v, list): return [f(x) for x in v]
        return v
    return f(pp)


def pin(S, **kw):
    S.host.wait_for_function("()=>/\\d{5}/.test(document.querySelector('#gamePinText').innerText)", timeout=20000)
    S.pin = S.host.inner_text("#gamePinText").strip()


def _entra(pg, S, icona=None, nom=None):
    pg.goto(f"{BASE}/join.html?pin={S.pin}&lang=va"); pg.wait_for_timeout(2500)
    if pg.locator("#pinModalInput").is_visible():
        if not pg.input_value("#pinModalInput"): pg.fill("#pinModalInput", S.pin)
        pg.locator("#pinModalSubmit").click(); pg.wait_for_timeout(1500)
    if icona is not None:
        ic = pg.locator("#icon-picker button")
        if ic.count(): ic.nth(icona).click(); pg.wait_for_timeout(400)
    if nom:
        pg.fill("#name", nom)
    pg.locator("#joinButton").click(); pg.wait_for_timeout(1500)


def fons_entra(S, n=2, icones=(11, 20, 7), noms=None, **kw):
    """Alumnat fictiu en segon pla (sense gravar): entren en la sala."""
    for i in range(n):
        c = S.b.new_context(locale=S.loc, viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
        S.ctxs.append(c); pg = c.new_page(); pg.on("dialog", lambda d: d.accept()); S.fons.append(pg)
        _entra(pg, S, icones[i % len(icones)], (noms or [None] * n)[i])


def _clica_resposta(pg, idx):
    g = pg.locator("#answerGrid button:visible")
    g.first.wait_for(state="visible", timeout=45000); pg.wait_for_timeout(600)
    g.nth(idx).click()


def fons_respon(S, idx=(0, 1, 2), **kw):
    """Cada jugador de fons respon (idx: llista, una per jugador) la pregunta actual."""
    for i, pg in enumerate(S.fons):
        try: _clica_resposta(pg, idx[i % len(idx)])
        except Exception as e: print("  (fons no respon)", e.__class__.__name__, flush=True)


def mobil_respon(S, idx=0, **kw):
    _clica_resposta(S.mob, idx)


def seguent(S, vegades=4, **kw):
    gf = S.host.frame_locator("#host-game-frame"); nb = gf.locator("#rankingNextBtn")
    nb.wait_for(state="visible", timeout=60000)
    for _ in range(vegades):
        S.host.wait_for_timeout(1500)
        if not nb.is_visible(): break
        nb.click()
    S.host.wait_for_timeout(800)


def salta_fins_final(S, **kw):
    """Salta les preguntes que queden fins al podi (fora de pla)."""
    gf = S.host.frame_locator("#host-game-frame")
    for k in range(14):
        try:
            if gf.locator("#downloadReportBtn").is_visible(): break
            sk = gf.locator("#skipQButton")
            if sk.is_visible(): sk.click(); S.host.wait_for_timeout(800)
            seguent(S, 3)
        except Exception as e:
            print("  salta", k, e.__class__.__name__, flush=True)
    gf.locator("#downloadReportBtn").wait_for(state="visible", timeout=60000)


def descarrega_informe(S, **kw):
    gf = S.host.frame_locator("#host-game-frame")
    with S.host.expect_download() as dl: gf.locator("#downloadReportBtn").click()
    f = Path(os.environ.get("EDUHOOT_TMP", "/tmp")) / "informe-prova.csv"; dl.value.save_as(str(f)); S.down["informe"] = str(f)


def mostra_csv(S, nom="informe", **kw):
    """Obri en una pestanya del vídeo una taula, com un full de càlcul, amb el CSV real descarregat."""
    rows = list(csv.reader(open(S.down[nom], encoding="utf-8-sig"), delimiter=";" if ";" in open(S.down[nom], encoding="utf-8-sig").readline() else ","))
    h = ["<style>body{font:14px system-ui;margin:0;background:#fff}.bar{background:#217346;color:#fff;padding:10px 16px;font-weight:600}"
         "table{border-collapse:collapse;margin:12px}td,th{border:1px solid #bbb;padding:4px 10px;white-space:nowrap}"
         "tr:first-child td{background:#e8f0e8;font-weight:700}</style><div class=bar>informe-partida.csv · full de càlcul</div><div id=t><table id=tb>"]
    for r in rows[:22]:
        h.append("<tr>" + "".join(f"<td>{html.escape(c[:34])}</td>" for c in r[:9]) + "</tr>")
    h.append("</table></div>")
    S.host.evaluate("""(h)=>{const d=document.createElement('div');d.id='__csv';d.style.cssText='position:fixed;inset:0;z-index:2147483000;background:#fff;overflow:hidden';
      const f=document.createElement('iframe');f.style.cssText='border:0;width:100%;height:100%';f.srcdoc=h;d.appendChild(f);document.body.appendChild(d)}""", "".join(h))


def tanca_csv(S, **kw):
    S.host.evaluate("()=>{const d=document.getElementById('__csv'); if(d) d.remove()}")


def login(S, **kw):
    """Inici de sessió amb el compte docent de demostració. Usuari i contrasenya arriben per l'entorn
    (EDUHOOT_USUARI i, via `pass show`, EDUHOOT_PASS); la contrasenya no s'imprimeix mai."""
    import subprocess
    pw = subprocess.run(["pass", "show", os.environ["EDUHOOT_PASS"]], capture_output=True, text=True).stdout.splitlines()[0]
    pg = S.host
    pg.wait_for_selector("input[name=uidField]", timeout=40000); pg.wait_for_timeout(1500)
    S.pas(pg, {"mark": ["input[name=uidField]"]}); pg.wait_for_timeout(700)
    S.pas(pg, {"fill": "input[name=uidField]", "text": os.environ["EDUHOOT_USUARI"], "delay": 70}); pg.wait_for_timeout(600)
    pg.keyboard.press("Enter")
    pg.wait_for_selector("input[name=password]", timeout=30000); pg.wait_for_timeout(2500)
    S.pas(pg, {"mark": ["input[name=password]"]}); pg.wait_for_timeout(700)
    S.pas(pg, {"fill": "input[name=password]", "text": pw, "delay": 70}); pg.wait_for_timeout(600)
    pw = None
    btn = "button:has-text('Continua'), button:has-text('Continue')"
    S.pas(pg, {"mark": [btn]}); pg.wait_for_timeout(800)
    S.pas(pg, {"click": btn})
    for _ in range(40):
        pg.wait_for_timeout(1000)
        if pg.url.startswith(BASE): break
    pg.wait_for_timeout(3000)


def fins_podi(S, **kw):
    """Respon amb tots els jugadors i avança fins al podi (fora de pla de les respostes ja explicades)."""
    gf = S.host.frame_locator("#host-game-frame")
    for _ in range(40):
        try:
            if gf.locator("#downloadReportBtn").is_visible(): break
            nb = gf.locator("#rankingNextBtn")
            if nb.is_visible():
                nb.click(); S.host.wait_for_timeout(1500); continue
            for pg in [S.mob] + S.fons:
                if pg is not None and pg.locator("#answerGrid button:visible").count():
                    try:
                        pg.wait_for_timeout(500); pg.locator("#answerGrid button:visible").first.click(timeout=3000)
                    except Exception: pass
        except Exception as e:
            print("  fins_podi", e.__class__.__name__, flush=True)
        S.host.wait_for_timeout(1200)
    gf.locator("#downloadReportBtn").wait_for(state="visible", timeout=60000)


def carrega_csv(S, nom="csv", fitxer="{FITXERS}/vertebrats.csv", **kw):
    """Registra un CSV preparat perquè mostra_csv el puga ensenyar com un full de càlcul."""
    S.down[nom] = subst({"f": fitxer}, S)["f"]


def mobil_entra(S, icona=3, **kw):
    _entra(S.mob, S, icona)


def llig_codi(S, **kw):
    """Llig el codi del deure acabat de crear (enllaç /homework/?code=...) i el guarda en S.codi."""
    S.codi = ""
    for _ in range(20):
        v = S.host.evaluate("""()=>{const t=[...document.querySelectorAll('input,textarea,a')].map(e=>e.value||e.href||'').join(' ')+' '+document.body.innerText;
          const m=t.match(/[?&]code=([A-Z0-9]{6,10})/)||t.match(/\\b([A-Z0-9]{8})\\b/); return m?m[1]:''}""")
        if v: S.codi = v; break
        S.host.wait_for_timeout(500)
    S.pin_codi = S.codi


def deure_respon(S, n=3, **kw):
    """L'alumne del mòbil contesta n preguntes del deure (fora de pla)."""
    for i in range(n):
        g = S.mob.locator("button.answer:visible")
        try:
            g.first.wait_for(state="visible", timeout=30000); S.mob.wait_for_timeout(4500); g.first.click()
            S.mob.wait_for_timeout(3500)
        except Exception as e:
            print("  deure_respon", e.__class__.__name__, flush=True)
            for t in ["Següent", "Continua", "Pregunta següent"]:
                bt = S.mob.get_by_role("button", name=t)
                if bt.count() and bt.first.is_visible(): bt.first.click(); break


def fons_ritme(S, preguntes=(2, 1), **kw):
    """Els jugadors de fons avancen pel seu compte en el mode «Al seu ritme»."""
    for i, pg in enumerate(S.fons):
        for k in range(preguntes[i % len(preguntes)]):
            try:
                g = pg.locator("#answerGrid button:visible"); g.first.wait_for(timeout=20000)
                pg.wait_for_timeout(600); g.nth(k % 2).click(); pg.wait_for_timeout(1800)
                nb = pg.locator("#spNextBtn")
                if nb.count() and nb.is_visible(): nb.click(); pg.wait_for_timeout(600)
            except Exception as e:
                print("  fons_ritme", e.__class__.__name__, flush=True); break


def exporta(S, valor, nom, targeta=".game-card:has(a[href*='id=76'])", **kw):
    """Tria una opció del desplegable d'exportar d'una targeta del quiz i desa el fitxer baixat."""
    with S.host.expect_download(timeout=60000) as dl:
        S.host.locator(targeta).first.evaluate("c=>{const s=c.querySelector('.export-icon__select'); s.value=arguments[0]; s.dispatchEvent(new Event('change',{bubbles:true}))}".replace("arguments[0]", repr(valor)))
    f = Path(os.environ.get("EDUHOOT_TMP", "/tmp")) / f"exportat-{nom}"
    dl.value.save_as(str(f)); S.down[nom] = str(f)


def obri_paper(S, targeta=".game-card:has(a[href*='id=76'])", **kw):
    S.host.locator(targeta).first.evaluate("c=>{const s=c.querySelector('.export-icon__select'); s.value='paper-template'; s.dispatchEvent(new Event('change',{bubbles:true}))}")
    S.host.wait_for_selector("#paper-generate", timeout=15000)


def genera_paper(S, nom="paper", **kw):
    with S.host.expect_download(timeout=60000) as dl:
        S.host.locator("#paper-generate").click()
    f = Path(os.environ.get("EDUHOOT_TMP", "/tmp")) / "paper-prova.pdf"
    dl.value.save_as(str(f)); S.down[nom] = str(f)


def mostra_pdf(S, nom="paper", **kw):
    """Mostra la primera pàgina d'un PDF baixat (convertida a imatge) damunt de la pàgina."""
    import base64, subprocess, tempfile
    d = tempfile.mkdtemp(prefix="pdf-")
    subprocess.run(["pdftoppm", "-png", "-r", "80", "-f", "1", "-l", "1", S.down[nom], f"{d}/p"], check=True)
    img = next(Path(d).glob("p*.png")).read_bytes()
    S.host.evaluate("""(b64)=>{const d=document.createElement('div');d.id='__pdf';d.style.cssText='position:fixed;inset:0;z-index:2147483000;background:#6b7280;display:flex;justify-content:center;align-items:center';
      const i=document.createElement('img');i.src='data:image/png;base64,'+b64;i.style.cssText='height:96%;box-shadow:0 6px 30px rgba(0,0,0,.5)';d.appendChild(i);document.body.appendChild(d)}""", base64.b64encode(img).decode())


def tanca_pdf(S, **kw):
    S.host.evaluate("()=>{const d=document.getElementById('__pdf'); if(d) d.remove()}")


def aules_puja(S, boto, fitxer, **kw):
    """Puja un fitxer amb el selector de fitxers de Moodle (Aules): botó que l'obri, «Penja un fitxer», fitxer, «Penja este fitxer»."""
    pg = S.host
    S.pas(pg, {"mark": [boto]}); pg.wait_for_timeout(800); S.pas(pg, {"click": boto}); pg.wait_for_timeout(1500)
    lk = "a:has-text('Penja un fitxer') >> visible=true"
    S.pas(pg, {"mark": [lk]}); pg.wait_for_timeout(800); S.pas(pg, {"click": lk}); pg.wait_for_timeout(900)
    pg.locator(".fp-upload-form input[type=file] >> visible=true").last.set_input_files(subst({"f": fitxer}, S)["f"]); pg.wait_for_timeout(800)
    bt = ".fp-upload-btn >> visible=true"
    S.pas(pg, {"mark": [bt]}); pg.wait_for_timeout(800); S.pas(pg, {"click": bt}); pg.wait_for_timeout(3000)


def diag(S, **kw):
    pg = S.host
    print("  DIAG", pg.url, pg.locator("button.answer").count(), pg.locator("#start-btn").count(),
          pg.evaluate("()=>[document.querySelector('#question-count')?.value, document.querySelector('#question-time')?.value, document.querySelector('#start-btn')?.disabled, document.body.innerText.slice(0,80).replace(/\\n/g,' ')]"), flush=True)
