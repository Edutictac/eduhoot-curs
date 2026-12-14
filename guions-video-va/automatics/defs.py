"""Genera els guions JSON (guioN-va.json) dels vídeos del curs d'EduHoot. Ús: python3 defs.py [nom ...]"""
import sys
from genera import *

B = "https://eduhoot-stage.edutictac.es"
CARD76 = ".game-card:has(a[href*='id=76'])"
SETSEL = "(e)=>{e.selectedIndex=%d; e.dispatchEvent(new Event('change',{bubbles:true}));}"


def v1_1():
    P = []
    P.append(vai("En este vídeo", f"{B}/?lang=va", "a.btn.primary[href='/create/']") + clic("Obrim", "a.btn.ghost[href='/create/']", 2500))
    P.append(js("Baixem", "()=>document.querySelector('#library').scrollIntoView({behavior:'smooth',block:'start'})", 1200)
             + mk("buscar per paraules", "#library-search") + mk("ordenar", "#library-sort")
             + mk("etiqueta", "button.tag:text-is('primaria')") + clic("Triem primària", "button.tag:text-is('primaria')", 1500))
    P.append(zoom("Abans de jugar-lo", CARD76 + " .game-actions", 1.6, 600)[:0]
             + mk("Abans de jugar-lo", CARD76 + " button[aria-label^='Veure les preguntes']", 1200)
             + clic("Abans de jugar-lo", CARD76 + " button[aria-label^='Veure les preguntes']", 3000)
             + [{"at": "És un qüestionari", "scroll": "h1, h2"}, {"at": "És un qüestionari", "wait": 1500}])
    P.append(vai("Ara premem", f"{B}/create/?lang=va", "#game-list " + CARD76.replace(".game-card", ".game-card"), wait=1800)
             + js("Ara premem", "()=>document.querySelector('#library').scrollIntoView({behavior:'smooth',block:'start'})", 900)
             + mk("Ara premem", CARD76 + " button[aria-label='Jugar']") + clic("S'obri la sala", CARD76 + " button[aria-label='Jugar']", 3500)
             + py("S'obri la sala", "pin"))
    P.append(mk("A dalt tenim", "#gamePinText") + mk("un número de cinc", "#gamePinText") + mk("l'enllaç directe", "#join-url-text")
             + mk("codi QR", "#join-qr") + zoom("L'alumnat pot usar", "#host-lobby", 1.0, 100)[:0])
    P.append(mk("Davall", "#host-options") + [{"at": "Davall", "scroll": "#host-options"}, {"at": "Cada opció", "move": "#host-options button.help-btn"}, {"at": "Cada opció", "wait": 1200}])
    P.append(mk("En Mostrar", "label:has(#opt-send-students)") + zoom("Si desmarquem", "section.opt-card:has(#opt-send-students)", 1.5, 2500) + unz("hauran de mirar"))
    P.append(mk("En Puntuació", "label:has(#opt-show-scores)") + [{"at": "En Puntuació", "wait": 1200}])
    P.append(mk("En Preguntes", ["label:has(#opt-rand-q)", "label:has(#opt-time)"]) + [{"at": "En Preguntes", "wait": 1200}])
    P.append(mk("I en Ritme", "#opt-name-mode") + mk("La primera", "#opt-name-mode") + clic("Si triem Aleatori", "#opt-name-mode label:has-text('Aleatori')", 1500))
    P.append(mk("La segona", "#opt-mode") + js("en directe", SETSEL.replace("%d", "0").join(["()=>(", ")(document.querySelector('#opt-mode'))"]), 800)
             + js("al seu ritme", SETSEL.replace("%d", "1").join(["()=>(", ")(document.querySelector('#opt-mode'))"]), 1000)
             + js("només projecció", SETSEL.replace("%d", "2").join(["()=>(", ")(document.querySelector('#opt-mode'))"]), 1000)
             + js("Ara deixem", SETSEL.replace("%d", "0").join(["()=>(", ")(document.querySelector('#opt-mode'))"]), 800))
    P.append(mk("la tercera", "#opt-auto") + [{"at": "En manual", "wait": 1500}])
    P.append(mk("Un avís", "#live-keep-open") + zoom("no hem de tancar", "#live-keep-open", 1.4, 2500) + unz("manté viva"))
    P.append([])
    escriu("guio-1-1-la-sala", P, carta("La sala: el PIN i les opcions", subtitol="Mòdul 1 · Curs obert d'EduHoot"))


TOT = {"1-1": v1_1}

def sel_val(sel, valor):
    return "()=>{const e=document.querySelector('%s'); e.value='%s'; e.dispatchEvent(new Event('change',{bubbles:true}));}" % (sel, valor)


def v2_1():
    P = []
    P.append(vai("Per a guardar", f"{B}/create/?lang=va", "summary.eta-chip") + mk("Ho fem amb el botó", "summary.eta-chip")
             + clic("Ho fem amb el botó", "summary.eta-chip", 1200))
    P.append(mk("S'obri la pantalla", "a.eta-item[href*='oidc/login']") + clic("S'obri la pantalla", "a.eta-item[href*='oidc/login']", 1000)
             + py("Escrivim", "login") + [{"at": "És el mateix accés", "wait": 800}])
    P.append(mk("Ja hem entrat", "summary.eta-chip") + zoom("el rol de professorat", "summary.eta-chip", 2.2, 1500) + unz("tres seccions")
             + mk("Partides", ["a.nav-games", "a.nav-homework", "#open-account"]))
    P.append(clic("Per a crear", "#library-create", 2500))
    P.append(omple("Un títol", "#name", "Els animals vertebrats · 3r de Primària"))
    P.append(mk("Les etiquetes", "#tags") + clic("primària", "#tag-suggestions button.tag:text-is('primaria')", 700)
             + clic("ciències naturals", "#tag-suggestions button.tag:text-is('ciencies-naturals')", 900))
    P.append(mk("La visibilitat", "#visibility") + js("Amb Només jo", sel_val("#visibility", "private"), 1200)
             + js("Amb Per enllaç", sel_val("#visibility", "unlisted"), 1500) + js("I amb Públic", sel_val("#visibility", "public"), 1500)
             + js("Mentre el preparem", sel_val("#visibility", "private"), 1200))
    P.append(mk("Si algun dia", ["#language", "#license", "#description"]) + [{"at": "Si algun dia", "wait": 2500}])
    P.append(omple("Escrivim l'enunciat", "#q1", "Quin d'estos animals és un mamífer?"))
    P.append(omple("Escrivim les quatre", "[id='1a1']", "Dofí", 200) + omple("Escrivim les quatre", "[id='1a2']", "Tauró", 200)
             + omple("Escrivim les quatre", "[id='1a3']", "Pingüí", 200) + omple("Escrivim les quatre", "[id='1a4']", "Tortuga marina", 400)
             + clic("Marquem la correcta", "input.answer-check[data-answer='1']", 600) + mk("dins de la mateixa", ".question-card[data-question='1'] .answers") + [{"at": "dins de la mateixa", "wait": 1500}])
    P.append(mk("El temps", "#time1") + [{"at": "El temps", "wait": 2200}])
    P.append(clic("Afegim una segona", "button:has-text('Afegir pregunta')", 1200)
             + [{"at": "de cert o fals", "scroll": ".question-card[data-question='2']"}]
             + mk("de cert o fals", "#type2") + js("de cert o fals", sel_val("#type2", "true-false"), 1200)
             + omple("Les aus tenen plomes", "#q2", "Les aus tenen plomes."))
    P.append(mk("Abans de guardar", "button:has-text('Jugar sense guardar')") + [{"at": "podem comprovar", "wait": 2000}])
    P.append(clic("premem Guardar quiz", "#save-bottom", 3500))
    P.append([{"at": "Ja el tenim", "scroll": "#game-list .game-card"}] + zoom("amb la seua fila", "#game-list .game-card:first-child .game-actions", 1.7, 3500))
    escriu("guio-2-1-crear-questionari", P, carta("Entrar i crear el teu qüestionari", subtitol="Mòdul 2 · Curs obert d'EduHoot"))


TOT["2-1"] = v2_1

LLISTA = ("()=>{const s=document.querySelector('%s');const r=s.getBoundingClientRect();const d=document.createElement('div');d.id='__llista';"
          "d.style.cssText=`position:fixed;left:${r.left}px;top:${r.bottom+2}px;min-width:${r.width}px;background:#fff;color:#111;border:1px solid #888;box-shadow:0 8px 24px rgba(0,0,0,.45);z-index:2147483600;font:16px system-ui`;"
          "[...s.options].forEach(o=>{const x=document.createElement('div');x.textContent=o.text;x.style.cssText='padding:7px 14px';d.appendChild(x)});document.body.appendChild(d)}")
SENSE_LLISTA = "()=>{const d=document.getElementById('__llista'); if(d) d.remove()}"


def card(n): return f".question-card[data-question='{n}']"
def va(at, n): return [{"at": at, "scroll": card(n)}, {"at": at, "wait": 600}]


def v2_2():
    P = []
    P.append(vai("EduHoot té huit", f"{B}/create/quiz-creator/?id=76&lang=va", "#q3", wait=2500)
             + js("EduHoot té huit", "()=>{const s=document.querySelector('#creator-pager-fixed .page-size select'); s.value='12'; s.dispatchEvent(new Event('change',{bubbles:true})); document.querySelector('#viewList').click()}", 1500) + va("EduHoot té huit", 3)
             + js("EduHoot té huit", LLISTA % "#type3", 800) + [{"at": "Triar bé", "wait": 2500}] + js("Triar bé", SENSE_LLISTA, 100))
    P.append(va("El més conegut", 3) + mk("El més conegut", "#type3") + [{"at": "El més conegut", "wait": 800}]
             + va("La resposta múltiple", 4) + mk("La resposta múltiple", card(4) + " .answers") + zoom("Si l'alumnat només", card(4) + " .answers", 1.4, 1500)[:0]
             + va("I el cert o fals", 5) + mk("I el cert o fals", "#type5") + [{"at": "I el cert o fals", "wait": 1500}])
    P.append(va("En la resposta curta", 6) + mk("En la resposta curta", "#type6") + mk("diverses formes", "#short6") + [{"at": "diverses formes", "wait": 1800}])
    P.append(va("En la numèrica", 7) + mk("En la numèrica", "#num7") + mk("podem acceptar un marge", "#tol7") + mk("Quantes potes", "#num7") + [{"at": "Quatre", "wait": 1500}])
    P.append(va("L'enquesta", 1) + mk("L'enquesta", "#type1") + [{"at": "Va molt bé", "wait": 1500}])
    P.append(va("Ara, dos tipus", 8) + mk("En la correspondència", card(8)) + [{"at": "Unim cada animal", "wait": 2500}])
    P.append(va("En l'ordenació", 9) + mk("En l'ordenació", card(9)) + [{"at": "Els escrivim", "wait": 2500}])
    P.append(va("Estes dues", 9) + mk("Estes dues", ["#time8", "#time9"]) + va("Per a afegir una imatge", 2) + mk("Per a afegir una imatge", "#img2")
             + [{"at": "EduHoot no guarda", "wait": 1500}] + zoom("Per això convé", card(2) + " .image-preview", 1.5, 2000) + unz("Wikimedia"))
    P.append(va("En el camp de vídeo", 2) + mk("En el camp de vídeo", "#vid2") + [{"at": "el vídeo es reprodueix", "wait": 2000}])
    P.append([])
    P.append(clic("Guardem", "#save-bottom", 3500))
    escriu("guio-2-2-tipus-de-pregunta", P, carta("Els tipus de pregunta, les imatges i els vídeos", subtitol="Mòdul 2 · Curs obert d'EduHoot"))


TOT["2-2"] = v2_2

ADR = ("()=>{const d=document.createElement('div');d.id='__adr';d.style.cssText='position:fixed;left:50%;top:12px;transform:translateX(-50%);width:62%;background:#fff;color:#222;"
       "border-radius:22px;padding:10px 20px;font:16px system-ui;box-shadow:0 4px 18px rgba(0,0,0,.45);z-index:2147483000';d.textContent='\\u{1F512} @@';document.body.appendChild(d)}")
SENSE_ADR = "()=>{const d=document.getElementById('__adr'); if(d) d.remove()}"
TOCA = "()=>{const m=document.querySelector('#feedback-modal'); if(m) m.click(); document.querySelectorAll('.solo-modal__content').forEach(e=>e.click())}"


def v4_2():
    P = []
    P.append(vai("EduHoot també", f"{B}/create/?lang=va", "#game-list .game-card", wait=1500) + js("EduHoot també", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + clic("El primer", CARD76 + " button[aria-label='Jugar en solitari']", 3000))
    P.append(mk("Abans de començar", "#question-count") + mk("quantes preguntes", "#question-count") + mk("quant de temps per pregunta", "#question-time")
             + mk("per a veure el resultat", "#feedback-seconds") + js("quantes preguntes", "()=>{const e=document.querySelector('#question-count'); e.value='2'; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true}))}", 800)
             + mk("mode fantasma", "label:has(#opt-ghost)") + [{"at": "mode fantasma", "wait": 1500}] + mk("Time Attack", "label:has(#opt-time-attack)") + [{"at": "Time Attack", "wait": 1500}]
             )
    P.append(mk("En els qüestionaris", "#start-btn") + [{"at": "En els qüestionaris", "wait": 900}] + clic("En els qüestionaris", "#start-btn", 3000) + espera("En els qüestionaris", "button.answer", 30) + [{"at": "En els qüestionaris", "wait": 4500}] + clic("En els qüestionaris", "button.answer >> nth=0", 3500)
             + espera("en acabar", "button.answer", 30) + [{"at": "en acabar", "wait": 4500}] + clic("en acabar", "button.answer >> nth=1", 3500)
             + espera("les nostres tres inicials", "#player-name", 40) + omple("les nostres tres inicials", "#player-name", "EDU", 600)
             + clic("rànquing", "#name-save", 2500))
    P.append(js("Per a compartir", ADR.replace("@@", "eduhoot.edutictac.es/solo/?id=76"), 600) + mk("Per a compartir", "#__adr") + [{"at": "L'alumnat el jugarà", "wait": 2500}] + js("L'alumnat el jugarà", SENSE_ADR, 100))
    P.append(vai("El segon mode", f"{B}/create/?lang=va", "#game-list .game-card", wait=1500) + js("El segon mode", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + clic("Cada pregunta", CARD76 + " button[aria-label^='Repassar amb targetes']", 3000) + clic("Cada pregunta", "#cards-start-all", 2000)
             + [{"at": "L'alumne pensa", "wait": 1500}] + clic("la gira", "#cards-flip", 2500))
    P.append(clic("Amb Validar", "#cards-flip", 800)[:0] + mk("Amb Validar", "#cards-live-validate-flip")
             + [{"at": "Amb Validar", "eval": "#cards-live-validate-flip", "js": "e=>{if(!e.checked) e.click()}"}, {"at": "Amb Validar", "wait": 800}]
             + clic("ha triat una opció", ".flashcard__option >> nth=1", 600) + clic("si era correcta", "#cards-flip", 2500) + js("en roig", TOCA, 600)
             + clic("en verd", "#cards-next", 1000) + clic("en verd", ".flashcard__option >> nth=0", 600) + clic("en verd", "#cards-flip", 2500) + js("en verd", TOCA, 600)
             + clic("en verd", "#cards-next", 1000) + clic("en verd", ".flashcard__option >> nth=2", 600) + clic("en verd", "#cards-flip", 2000) + js("en verd", TOCA, 600))
    P.append(clic("En acabar", "#cards-exit", 2000) + mk("Repetir les no sabudes", "#cards-start-unknown") + [{"at": "Així es concentra", "wait": 2500}])
    P.append(vai("I el tercer", f"{B}/create/?lang=va", "#game-list .game-card", wait=1500) + js("I el tercer", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + clic("de dos a quatre", CARD76 + " button[aria-label='Multijugador']", 3000)
             + js("de dos a quatre", "()=>{const s=document.querySelector('#player-count'); s.value='3'; s.dispatchEvent(new Event('change',{bubbles:true}))}", 1500)
             + mk("És ideal", "#player-names") + [{"at": "És ideal", "wait": 1500}] + clic("racons", "#start-btn", 4000) + [{"at": "tauleta compartida", "wait": 2500}])
    escriu("guio-4-2-a-soles-targetes-multijugador", P, carta("A soles, targetes i multijugador", subtitol="Mòdul 4 · Curs obert d'EduHoot"))


TOT["4-2"] = v4_2

FR = "iframe#host-game-frame >> internal:control=enter-frame >> "
M = "m"


def m(passos):
    """Marca els passos per a la pantalla del mòbil."""
    for p in passos: p["on"] = M
    return passos


def v1_2():
    P = []
    P.append(vai("Tenim la sala", B + "/host/?id={QUIZ}&lang=va", "#gamePinText", wait=2000) + py("Tenim la sala", "pin")
             + js("Tenim la sala", "()=>{const e=document.querySelector('#opt-time'); e.value='120'; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true}));}", 100)
             + clic("Tenim la sala", "#opt-name-mode label:has-text('Aleatori')", 800)
             + m(vai("Ara entrem", B + "/?lang=va", "a.btn.primary[href='/join.html']", wait=1000)) + [{"at": "Ara entrem", "mobil_mostra": 1}])
    P.append(m(mk("prem Jugar ara", "a.btn.primary[href='/join.html']")) + m(clic("prem Jugar ara", "a.btn.primary[href='/join.html']", 1500))
             + m(mk("escriu el PIN", "#pinModalInput")) + m([{"at": "escriu el PIN", "fill": "#pinModalInput", "text": "{pin}", "delay": 120}])
             + m(clic("escanejar", "#pinModalSubmit", 2500)))
    P.append([{"at": "el nom ja ve posat", "wait": 1800}]
             + m(clic("triar una icona", "#icon-picker button >> nth=3", 900)) + m(clic("prémer Entrar", "#joinButton", 2500)))
    P.append([{"at": "A la sala", "mobil_amaga": 1}] + py("A la sala", "fons_entra", n=2, icones=[11, 20])
             + mk("A la sala", "#players") + [{"at": "a mesura que entren", "wait": 1500}]
             + zoom("Si algú posara", "#players", 1.5, 1500) + mk("el podríem expulsar", "#players button:has-text('Expulsar') >> nth=0") + [{"at": "el podríem expulsar", "wait": 1800}] + unz("el podríem expulsar"))
    P.append(clic("premem Inicia partida", "#start", 7000))
    P.append([{"at": "Després d'un compte", "mobil_mostra": 1}] + [{"at": "En la pantalla de la classe", "wait": 1500}] + mk("En la pantalla de la classe", FR + "#hostAnswers")
             + m(mk("En el mòbil", "#answerGrid")) + [{"at": "En el mòbil", "wait": 2500}])
    P.append(mk("Mentre responen", [FR + "#playersAnswered", FR + "#timerText"]) + [{"at": "Mentre responen", "wait": 1500}]
             + mk("pausa", FR + "#timerPauseBtn") + mk("quinze segons", FR + "#timerAddBtn") + mk("saltar la pregunta", FR + "#skipQButton") + [{"at": "saltar la pregunta", "wait": 1500}])
    P.append(m(espera("L'alumne respon", "#answerGrid button:visible", 40)) + [{"at": "L'alumne respon", "wait": 4500}]
             + m(mk("L'alumne respon", "#answerGrid button:has-text('Dofí')")) + [{"at": "L'alumne respon", "wait": 900}]
             + m([{"at": "L'alumne respon", "click": "#answerGrid button:has-text('Dofí')"}]) + py("L'alumne respon", "fons_respon", idx=[1, 0])
             + [{"at": "li diu si ha encertat", "wait": 800}] + m(mk("li diu si ha encertat", "#message")) + [{"at": "li diu si ha encertat", "wait": 2500}])
    P.append([{"at": "Quan s'acaba", "mobil_amaga": 1}] + espera("Quan s'acaba", FR + "#resultsChart", 60) + mk("Quan s'acaba", FR + "#resultsChart") + [{"at": "Quan s'acaba", "wait": 2500}]
             + [{"at": "Este és el moment", "wait": 3000}] + [{"at": "per què semblava", "wait": 2000}])
    P.append(mk("Després, el rànquing", FR + "#rankingNextBtn") + clic("Després, el rànquing", FR + "#rankingNextBtn", 2500)
             + mk("Premem Següent", FR + "#rankingNextBtn") + [{"at": "Premem Següent", "wait": 1200}] + clic("Premem Següent", FR + "#rankingNextBtn", 3000))
    P.append([{"at": "En esta pregunta", "mobil_mostra": 1}] + m(espera("En esta pregunta", "#raiseHandBtn", 40)) + [{"at": "En esta pregunta", "wait": 3500}]
             + m(mk("alça la mà", "#raiseHandBtn")) + [{"at": "alça la mà", "wait": 800}] + m([{"at": "alça la mà", "click": "#raiseHandBtn"}]) + [{"at": "alça la mà", "wait": 1500}]
             + mk("apareix una mà", FR + "#answerStatus") + [{"at": "apareix una mà", "wait": 2500}])
    P.append(m(mk("Després tria", "#answerGrid button:has-text('Ratpenat')")) + [{"at": "Després tria", "wait": 900}]
             + m([{"at": "Després tria", "click": "#answerGrid button:has-text('Ratpenat')"}]) + py("Després tria", "fons_respon", idx=[0, 1])
             + [{"at": "Fixa't", "wait": 1200}] + m(mk("Fixa't", "#message")) + [{"at": "Fixa't", "wait": 2500}])
    P.append(py("En acabar", "fins_podi") + [{"at": "L'alumnat veu", "wait": 3500}])
    P.append([{"at": "I ara", "mobil_amaga": 1}] + mk("I ara", FR + "#downloadReportBtn") + [{"at": "Descarregar informe", "wait": 1200}]
             + py("Descarregar informe", "descarrega_informe") + py("full de càlcul", "mostra_csv", nom="informe"))
    P.append(mk("Té un resum", "#__csv") + [{"at": "Té un resum", "wait": 3000}] + [{"at": "només es conserva", "wait": 3000}] + py("convé descarregar-lo", "tanca_csv"))
    P.append([])
    escriu("guio-1-2-una-partida", P, carta("Una partida de principi a fi", subtitol="Mòdul 1 · Curs obert d'EduHoot"), mobil=True)


TOT["1-2"] = v1_2

OK_DIALEG = "()=>{const b=document.querySelector('.eh-dialog__ok'); if(b) b.click()}"
LIB = B + "/create/?lang=va"


def obri_importar(at):
    return (vai(at, LIB, "details#csv-import > summary", wait=1500) + mk(at, "details#csv-import > summary")
            + clic(at, "details#csv-import > summary", 1500))


def importa(at, fitxer, nom):
    return ([{"at": at, "wait": 600}] + js(at, OK_DIALEG, 800) + [{"at": at, "scroll": "#csv-form"}]
            + mk(at, "#csv-file") + [{"at": at, "wait": 800}] + [{"at": at, "puja": {"clic": "#csv-file", "fitxer": fitxer}}, {"at": at, "wait": 800}]
            + omple(at, "#csv-name", nom, 600) + clic(at, "#csv-form button[type=submit]", 4000))


def v3_2():
    P = []
    P.append(obri_importar("Si ja tens"))
    P.append(mk("tres formats", ".eh-dialog__panel") + mk("GIFT i XML", ".eh-dialog__items") + [{"at": "GIFT i XML", "wait": 4000}] + [{"at": "una taula", "wait": 1500}] + js("una taula", OK_DIALEG, 500))
    P.append(vai("En Aules", "{AULES}/question/edit.php?cmid={AULES_GIFT}&lang=ca_valencia", "#region-main", wait=2500)
             + mk("el banc de preguntes", ".tertiary-navigation") + [{"at": "el banc de preguntes", "wait": 1500}]
             + vai("té l'opció Exporta", "{AULES}/question/bank/exportquestions/export.php?cmid={AULES_GIFT}&lang=ca_valencia", "#id_format_gift", wait=2500)
             + clic("Triem el format GIFT", "label:has(#id_format_gift)", 900) + clic("descarreguem el fitxer", "#id_submitbutton", 3500))
    P.append(obri_importar("En EduHoot") + importa("triem el fitxer", "{FITXERS}/vertebrats.gift", "[Prova curs] GIFT d'Aules"))
    P.append(mk("ja està en la biblioteca", "#csv-status") + [{"at": "ja està en la biblioteca", "wait": 1500}]
             + mk("Podem jugar-lo", "#csv-status button:has-text('Jugar')") + mk("editar-lo", "#csv-status button:has-text('Editar')")
             + clic("editar-lo", "#csv-status button:has-text('Editar')", 3500) + [{"at": "Convé revisar-lo", "wait": 2500}])
    P.append(py("El CSV", "carrega_csv") + py("El CSV", "mostra_csv", nom="csv") + mk("Cada fila", "#__csv") + [{"at": "el temps i el número", "wait": 3500}])
    P.append(py("El pugem", "tanca_csv") + obri_importar("El pugem") + importa("El pugem", "{FITXERS}/vertebrats.csv", "[Prova curs] CSV"))
    P.append(obri_importar("Per últim") + js("Per últim", OK_DIALEG, 800) + [{"at": "Per últim", "scroll": "#kahoot-url"}] + mk("Per últim", "#kahoot-url")
             + mk("pots enganxar-ne", "#kahoot-url") + mk("importar-los", "button:has-text('Importar des de Kahoot')") + [{"at": "respecta l'autoria", "wait": 3000}])
    escriu("guio-3-2-importar", P, carta("Importar les preguntes que ja tens", subtitol="Mòdul 3 · Curs obert d'EduHoot"), extra={"privacitat_js": PRIV_TOT})


TOT["3-2"] = v3_2

DIAPOS = "{DIAPOS}"


def dia(at, f, n, k=None):
    """Mostra la diapositiva n (dins del fitxer f) amb k fragments visibles."""
    return js(at, f"()=>diapo({n}{'' if k is None else ',' + str(k)})", 200)


def slide_url(f, n): return f"{DIAPOS}/{f}#{n}"


def v0():
    P = []
    P.append(vai("Benvinguda", B + "/?lang=va", "a.btn.primary[href='/join.html']", wait=2500))
    P.append(vai("Amb EduHoot projectes", B + "/host/?id={QUIZ}&lang=va", "#gamePinText", wait=1500) + py("Amb EduHoot projectes", "pin")
             + clic("Amb EduHoot projectes", "#opt-name-mode label:has-text('Aleatori')", 400)
             + py("Amb EduHoot projectes", "fons_entra", n=3, icones=[11, 20, 7])
             + m(vai("Amb EduHoot projectes", B + "/?lang=va", "a.btn.primary[href='/join.html']", wait=500)) + py("Amb EduHoot projectes", "mobil_entra", icona=3)
             + [{"at": "Amb EduHoot projectes", "wait": 1500}] + mk("Amb EduHoot projectes", "#players") + [{"at": "Amb EduHoot projectes", "wait": 2500}]
             + [{"at": "i en uns segons", "unmark": 1}] + [{"at": "i en uns segons", "click": "#start"}, {"at": "i en uns segons", "wait": 7000}]
             + [{"at": "i en uns segons", "mobil_mostra": 1}]
             + [{"at": "I tot això", "wait": 3000}] + m(mk("I tot això", "#answerGrid")) + [{"at": "entra amb un codi", "wait": 2500}])
    P.append(vai("Si has usat", slide_url("v0.html", 2), "section.on", wait=300) + [{"at": "Si has usat", "mobil_amaga": 1}] + dia("Si has usat", "v0.html", 2, 0)
             + dia("programari lliure", "v0.html", 2, 1)[:0] + dia("programari lliure", "v0.html", 2, 1) + dia("lliure i gratuït", "v0.html", 2, 2) + dia("huit tipus", "v0.html", 2, 3)
             + dia("Aules", "v0.html", 2, 4) + dia("deures", "v0.html", 2, 5))
    P.append(vai("El curs té", slide_url("v0.html", 3), "section.on", wait=300) + dia("El curs té", "v0.html", 3, 0) + dia("set mòduls", "v0.html", 3, 1)
             + dia("En el mòdul 1", "v0.html", 3, 2) + dia("En el 2 i el 3", "v0.html", 3, 4) + dia("En el 4", "v0.html", 3, 5) + dia("En el 5", "v0.html", 3, 6) + dia("I en el 6", "v0.html", 3, 7))
    P.append(vai("Cada mòdul", slide_url("v0.html", 4), "section.on", wait=300) + dia("Cada mòdul", "v0.html", 4, 0) + dia("apunts amb captures", "v0.html", 4, 1)
             + dia("un o dos vídeos", "v0.html", 4, 2) + dia("una pràctica", "v0.html", 4, 3) + dia("autoavaluació", "v0.html", 4, 4))
    P.append(vai("Si només tens", slide_url("v0.html", 5), "section.on", wait=300) + dia("Si només tens", "v0.html", 5))
    escriu("guio-0-presentacio", P, carta("Benvinguda al curs d'EduHoot", subtitol="Mòdul 0 · Curs obert"), mobil=True, extra={"cursor": True})


def v6_1():
    F = "v61.html"
    P = []
    P.append(vai("Ja saps", slide_url(F, 1), "section.on", wait=300))
    P.append(vai("Comencem", slide_url(F, 2), "section.on", wait=300) + dia("Comencem", F, 2, 0) + dia("una sola idea", F, 2, 1) + dia("enunciat curt", F, 2, 2) + dia("distractors que diagnostiquen", F, 2, 3))
    P.append(vai("Per exemple", slide_url(F, 3), "section.on", wait=300) + dia("Per exemple", F, 3, 0) + dia("un terç o un quart", F, 3, 1)[:0] + dia("Si molta gent", F, 3, 2) + dia("eixa és la idea", F, 3, 3))
    P.append(vai("Per això", slide_url(F, 4), "section.on", wait=300))
    P.append(vai("Una tècnica", slide_url(F, 5), "section.on", wait=300) + dia("Una tècnica", F, 5, 0) + dia("votar,", F, 5, 1) + dia("discutir en parelles", F, 5, 2) + dia("tornar a votar", F, 5, 3) + dia("Si la resposta", F, 5, 4))
    P.append(vai("Sobre la competició", B + "/host/?id={QUIZ}&lang=va", "#gamePinText", wait=1500) + py("Sobre la competició", "pin")
             + mk("Quan no el vulguem", "label:has(#opt-show-scores)") + clic("Quan no el vulguem", "label:has(#opt-show-scores)", 800)
             + mk("usar noms aleatoris", "#opt-name-mode") + clic("usar noms aleatoris", "#opt-name-mode label:has-text('Aleatori')", 800)
             + [{"at": "compartint un dispositiu", "wait": 1500}])
    P.append(vai("I perquè tothom", slide_url(F, 6), "section.on", wait=300) + dia("I perquè tothom", F, 6, 0) + dia("Diverses formes de representació", F, 6, 0)[:0] + dia("el botó d'altaveu", F, 6, 1) + dia("les respostes tenen forma", F, 6, 2) + dia("imatges i vídeo", F, 6, 3))
    P.append(vai("Diverses formes d'expressió", slide_url(F, 7), "section.on", wait=300) + dia("Diverses formes d'expressió", F, 7, 0) + dia("triar,", F, 7, 1) + dia("escriure", F, 7, 2) + dia("relacionar", F, 7, 3) + dia("respondre en paper", F, 7, 4))
    P.append(vai("I diverses formes d'implicació", slide_url(F, 8), "section.on", wait=300) + dia("I diverses formes d'implicació", F, 8, 0) + dia("triar el mode", F, 8, 1) + dia("repetir sense", F, 8, 2) + dia("donar veu", F, 8, 3))
    P.append(vai("Per últim", slide_url(F, 9), "section.on", wait=300) + dia("Per últim", F, 9, 0) + dia("sobrenom", F, 9, 1) + dia("no porten dades", F, 9, 2) + dia("esborrem els resultats", F, 9, 3))
    P.append(vai("I si un qüestionari", slide_url(F, 10), "section.on", wait=300))
    escriu("guio-6-1-bones-preguntes-i-inclusio", P, carta("Bones preguntes i inclusió", subtitol="Mòdul 6 · Curs obert d'EduHoot"), extra={"cursor": False})


TOT["0"] = v0
TOT["6-1"] = v6_1

def v4_1():
    P = []
    ritme = "()=>{const e=document.querySelector('#opt-mode'); e.selectedIndex=1; e.dispatchEvent(new Event('change',{bubbles:true}));}"
    P.append(vai("En una partida", B + "/host/?id={QUIZ}&lang=va", "#gamePinText", wait=2000) + py("En una partida", "pin")
             + clic("En una partida", "#opt-name-mode label:has-text('Aleatori')", 400)
             + mk("Per a això", "#opt-mode") + js("Per a això", ritme, 1500) + [{"at": "Per a això", "wait": 2000}])
    P.append([{"at": "L'alumnat entra", "mobil_mostra": 1}] + m(vai("L'alumnat entra", B + "/join.html?lang=va", "#pinModalInput", wait=800))
             + m(mk("L'alumnat entra", "#pinModalInput")) + m([{"at": "L'alumnat entra", "fill": "#pinModalInput", "text": "{pin}", "delay": 120}])
             + m(clic("L'alumnat entra", "#pinModalSubmit", 2500)) + m(clic("L'alumnat entra", "#icon-picker button >> nth=5", 800)) + m(clic("L'alumnat entra", "#joinButton", 2500))
             + py("L'alumnat entra", "fons_entra", n=2, icones=[11, 20]) + mk("Però quan iniciem", "#start") + clic("Però quan iniciem", "#start", 5000)
             + m(espera("cada alumne", "#answerGrid button:visible", 40)) + [{"at": "cada alumne", "wait": 4000}]
             + m([{"at": "cada alumne", "click": "#answerGrid button:has-text('Dofí')"}, {"at": "cada alumne", "wait": 2500}])
             + m(mk("Pregunta següent", "#spNextBtn")) + [{"at": "Pregunta següent", "wait": 1500}] + m([{"at": "Pregunta següent", "click": "#spNextBtn"}, {"at": "Pregunta següent", "wait": 1500}]))
    P.append([{"at": "En la nostra pantalla", "mobil_amaga": 1}] + py("En la nostra pantalla", "fons_ritme", preguntes=[2, 1])
             + mk("En la nostra pantalla", FR + "#spList") + [{"at": "veiem per quina pregunta", "wait": 2500}]
             + mk("sense puntuacions", FR + "label:has(#spHostScores)") + [{"at": "sense puntuacions", "wait": 1800}]
             + mk("acostar-nos", FR + "#spList") + [{"at": "acostar-nos", "wait": 1500}])
    P.append(mk("podem tancar esta finestra", FR + "#spSummary") + [{"at": "podem tancar esta finestra", "wait": 2500}]
             + mk("Quan vulguem acabar", FR + "#spEndBtn") + [{"at": "Quan vulguem acabar", "wait": 1500}] + clic("Quan vulguem acabar", FR + "#spEndBtn", 3000))
    P.append(vai("I si volem", LIB, "#game-list .game-card", wait=1500) + js("I si volem", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + mk("premem el botó de deures", CARD78 + " button[aria-label^='Crear deure']") + clic("premem el botó de deures", CARD78 + " button[aria-label^='Crear deure']", 3000))
    P.append(omple("Posem un títol", "#hwFTitle", "Repàs d'animals vertebrats", 400) + mk("la data límit", "#hwFDeadline") + [{"at": "la data límit", "wait": 1500}]
             + mk("quants intents", "#hwFAttempts") + js("Dos intents", "()=>{const e=document.querySelector('#hwFAttempts'); e.value='2'; e.dispatchEvent(new Event('change',{bubbles:true}));}", 1200))
    P.append(mk("Mostrar la resposta correcta", "label:has(#hwFShow)") + [{"at": "Mostrar la resposta correcta", "wait": 2000}]
             + mk("Barrejar les respostes", "label:has(#hwFShuffle)") + [{"at": "Barrejar les respostes", "wait": 2000}])
    P.append(mk("Premem Crear deure", "#hwCreateBtn") + clic("Premem Crear deure", "#hwCreateBtn", 3500) + py("EduHoot ens dona", "llig_codi") + [{"at": "publiquem en Aules", "wait": 3000}])
    P.append([{"at": "L'alumne obri", "mobil_mostra": 1}] + m(vai("L'alumne obri", B + "/homework/?code={codi}&lang=va", "#hwName", wait=800))
             + m(mk("escriu el seu nom", "#hwName")) + m([{"at": "escriu el seu nom", "fill": "#hwName", "text": "Llebre", "delay": 120}])
             + m(clic("En començar", "#hwSubmit", 2500)) + m(mk("rep un codi", "#hwEntry")) + [{"at": "Si tanca el navegador", "wait": 3500}]
             + m(clic("segon intent", "#hwCodeGo", 1500)) + py("segon intent", "deure_respon", n=3))
    P.append([{"at": "Quan l'alumnat", "mobil_amaga": 1}] + vai("Quan l'alumnat", LIB, "a.nav-homework", wait=1000) + clic("Quan l'alumnat", "a.nav-homework", 3000)
             + [{"at": "per alumne", "wait": 3000}] + [{"at": "També els podem", "wait": 2500}])
    P.append([])
    escriu("guio-4-1-al-seu-ritme-i-deures", P, carta("Al seu ritme i deures", subtitol="Mòdul 4 · Curs obert d'EduHoot"), mobil=True)


CARD78 = ".game-card:has(a[href*='id={QUIZ}'])"
TOT["4-1"] = v4_1

CARD76J = ".game-card:has(a[href*='id=76'])"
LLISTA_EXPORT = ("()=>{const c=document.querySelector(\"%s\");const s=c.querySelector('.export-icon__select');const r=c.querySelector('.export-icon').getBoundingClientRect();"
                 "const d=document.createElement('div');d.id='__llista';d.style.cssText=`position:fixed;left:${Math.min(r.left,innerWidth-260)}px;top:${r.bottom+2}px;width:250px;background:#fff;color:#111;border:1px solid #888;box-shadow:0 8px 24px rgba(0,0,0,.45);z-index:2147483600;font:15px system-ui;max-height:${innerHeight-r.bottom-10}px;overflow:hidden`;"
                 "s.querySelectorAll('optgroup').forEach(g=>{const h=document.createElement('div');h.textContent=g.label;h.style.cssText='padding:5px 10px;font-weight:700;background:#eef;color:#223';d.appendChild(h);"
                 "g.querySelectorAll('option').forEach(o=>{const x=document.createElement('div');x.textContent=o.text;x.style.cssText='padding:4px 18px';d.appendChild(x)})});document.body.appendChild(d)}") % CARD76J
BANC = "{AULES}/question/edit.php?cmid=%s&lang=ca_valencia"


def v5_1():
    P = []
    P.append(vai("Quan una partida", LIB, "a.nav-games", wait=1200) + mk("Si hem entrat", "a.nav-games") + clic("en Partides", "a.nav-games", 3000))
    P.append(mk("Cada targeta", "#ptCards") + [{"at": "Cada targeta", "wait": 1500}] + mk("Amb Resultats", "#ptCards .game-card:has-text('3r de Primària') button:has-text('Resultats') >> nth=0")
             + clic("Amb Resultats", "#ptCards .game-card:has-text('3r de Primària') button:has-text('Resultats') >> nth=0", 3500)
             + [{"at": "noranta dies", "wait": 2500}] + [{"at": "convé esborrar-les", "wait": 2500}])
    P.append([{"at": "Més que la classificació", "wait": 3500}] + [{"at": "Eixa és la idea", "wait": 2500}])
    P.append(vai("Un qüestionari", LIB, "#game-list .game-card", wait=1500) + js("Un qüestionari", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + mk("El botó d'exportar", CARD76J + " label.export-icon") + js("té cinc grups", LLISTA_EXPORT, 600) + [{"at": "té cinc grups", "wait": 3500}] + js("SCORM", "()=>{const d=document.getElementById('__llista'); if(d) d.remove()}", 100))
    P.append(mk("Per a portar", CARD76J + " label.export-icon") + [{"at": "triem Exportar", "wait": 900}] + py("triem Exportar", "exporta", valor="moodle", nom="xml") + [{"at": "triem Exportar", "wait": 2500}])
    P.append(vai("En Aules", BANC % "{AULES_XML}", "#region-main", wait=2500)
             + mk("obrim el banc", ".tertiary-navigation") + [{"at": "obrim el banc", "wait": 1500}]
             + vai("triem Importa", "{AULES}/question/bank/importquestions/import.php?cmid={AULES_XML}&lang=ca_valencia", "#id_format_xml", wait=2500)
             + clic("el format XML", "label:has(#id_format_xml)", 900) + py("pugem el fitxer", "aules_puja", boto=".fp-btn-choose", fitxer="{FITXERS}/vertebrats-moodle.xml")
             + clic("Importa", "#id_submitbutton", 3500) + [{"at": "Importa", "wait": 1500}])
    P.append(mk("Les preguntes ja són", "input[value='Continua'], button:has-text('Continua'), a:has-text('Continua')") + clic("Les preguntes ja són", "input[value='Continua'], button:has-text('Continua'), a:has-text('Continua')", 4000)
             + mk("les podem usar", "#region-main") + [{"at": "les podem usar", "wait": 3000}])
    P.append(vai("L'altra opció", LIB, "#game-list .game-card", wait=1500) + js("L'altra opció", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + mk("L'alumnat juga", CARD76J + " label.export-icon") + js("L'alumnat juga", LLISTA_EXPORT, 600) + [{"at": "el mode individual", "wait": 2500}]
             + js("El qüestionari ha de ser", "()=>{const d=document.getElementById('__llista'); if(d) d.remove()}", 100)
             + py("El qüestionari ha de ser", "exporta", valor="scorm-12", nom="scorm") + [{"at": "El qüestionari ha de ser", "wait": 2000}])
    P.append(vai("En Aules afegim", "{AULES}/course/modedit.php?add=scorm&course={AULES_CURS}&section=0&return=0&lang=ca_valencia", "#id_name", wait=2500)
             + omple("En Aules afegim", "#id_name", "EduHoot SCORM — esborrar", 400)
             + js("En Aules afegim", "()=>{document.querySelector('#id_visible').value='0'}", 200)
             + py("hi pugem el fitxer", "aules_puja", boto="#fitem_id_packagefile .fp-btn-add", fitxer="{FITXERS}/vertebrats-scorm12.zip")
             + clic("hi pugem el fitxer", "#id_submitbutton", 4500) + clic("hi pugem el fitxer", "#region-main input[type=submit], #region-main button[type=submit]", 12000)
             + [{"at": "hi pugem el fitxer", "wait": 3000}])
    P.append(vai("I si a l'aula", LIB, "#game-list .game-card", wait=1500) + js("I si a l'aula", "()=>document.querySelector('#library').scrollIntoView({block:'start'})", 600)
             + mk("Tenim el mode paper", CARD76J + " label.export-icon") + py("Triem Plantilla", "obri_paper") + mk("Triem Plantilla", ".paper-dialog") + [{"at": "Triem Plantilla", "wait": 2500}])
    P.append(mk("Triem l'ordre", "#paper-order") + mk("el marcatge", "#paper-marking")
             + js("per formes", "()=>{const e=document.querySelector('#paper-marking'); e.value='shape'; e.dispatchEvent(new Event('change',{bubbles:true}))}", 1200)
             + mk("Generem el PDF", "#paper-generate") + [{"at": "Generem el PDF", "wait": 900}] + py("Generem el PDF", "genera_paper") + py("l'imprimim", "mostra_pdf") + [{"at": "l'imprimim", "wait": 3000}])
    P.append(py("Després, en la sala", "tanca_pdf") + vai("Després, en la sala", B + "/host/?id=76&lang=va", "#gamePinText", wait=2000)
             + mk("el mode Només projecció", "#opt-mode") + js("el mode Només projecció", "()=>{const e=document.querySelector('#opt-mode'); e.selectedIndex=2; e.dispatchEvent(new Event('change',{bubbles:true}));}", 1800)
             + [{"at": "No hi ha PIN", "wait": 2500}] + mk("projectem les preguntes", "#start") + clic("projectem les preguntes", "#start", 6000) + [{"at": "una targeta amb la forma", "wait": 3000}])
    P.append([])
    escriu("guio-5-1-resultats-aules-paper", P, carta("Resultats, Aules i paper", subtitol="Mòdul 5 · Curs obert d'EduHoot"), extra={"privacitat_js": PRIV_TOT})


TOT["5-1"] = v5_1

if __name__ == "__main__":
    for k in (sys.argv[1:] or TOT):
        TOT[k]()
