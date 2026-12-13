# Estudi funcional d'EduHoot (base del curs obert)

Data: 13-12-2026. Estudiat sobre `origin/main` del repo d'EduHoot i sobre producció.

## Versions

- **Producció**: 2.1.0 (`stage-2026.12.04-4`, `/api/version`), igual que `origin/main`.
- **Stage**: 2.2.0 (`stage-2026.12.12-1`, 69 commits més). Canvia el que eixiria als vídeos: editor redissenyat, pantalla pròpia de cada quiz (👁️) amb edició d'una sola pregunta, Generador IA amb assistent en 3 passos o vista avançada, mode paper (PDF i «Només projecció»), Time Attack als deures, finestres pròpies en lloc d'`alert()`, «Professorat» → «Biblioteca», administració amb F8. Font: `WHATSNEW.md` de Stage.
- Producció: Authentik actiu (només docents), Google desactivat, identitat d'alumnat de Commons desactivada, 139 quizzes públics.

## Rols

- **Sense compte**: pot crear, importar i llançar. «Només jo» caduca en 24 h; «Per enllaç» i «Públic» es guarden sense propietari, i un públic creat així no es pot editar després.
- **Docent (compte EduTicTac/Authentik, rol editor)**: biblioteca pròpia, Partides (historial de 90 dies), Deures, «Desar al meu compte» per a quizzes creats abans sense sessió.
- **Alumnat**: mai té compte; entra amb nom i icona (40 emojis) o amb un nom aleatori.

## Biblioteca (`/create/`)

- Panells: Generador IA, Importar, Catàleg.
- Catàleg: cerca sense accents, ordenació, etiquetes com a carpetes (qualsevol/totes), «Només els meus», targetes o llista.
- Cada targeta té visibilitat i «Permetre còpia», etiquetes i estrelles (públics).
- Accions per icona: ▶️ jugar, 👤 solo, 🔁 targetes, 👥 multijugador, 📑 deure, 📤 exportar, ✏️ editar, 📋 còpia, 🗑️ eliminar.
- Exportació: CSV, XML de Moodle, PDF (normal, sense respostes, aleatori), DOCX i ODT, SCORM 1.2/2004.
- Visibilitat: Només jo (privat), Per enllaç/ID, Públic.

## Editor (`/create/quiz-creator/`)

- Dades: títol, etiquetes (n'hi ha d'haver almenys una), visibilitat, còpia, idioma del contingut, llicència, descripció.
- 8 tipus de pregunta: quiz, resposta múltiple, cert/fals, resposta curta (`a|b`), numèrica amb tolerància, enquesta, correspondència (amb impostores), ordenar (9 modes de puntuació de Moodle).
- Com a màxim 4 opcions. Temps de 5 a 120 s (20 per defecte).
- Imatge i vídeo només per URL (YouTube nocookie o MP4). No es pot pujar imatges, no hi ha àudio ni punts per pregunta, i les preguntes no es poden reordenar ni duplicar.
- Botons: Guardar, Jugar sense guardar, Cancel·lar. En 2.1.0, guardar un quiz nou porta directament a la sala de l'amfitrió.

## Importar i generar

- **Fitxer**: CSV, GIFT o XML de Moodle.
- **Format CSV** (`;`): `Tipo;Pregunta;R1;R2;R3;R4;Tiempo;Correcta;URL Imagen;Video;Texto;Numero;Tolerancia`.
- **IA**: EduHoot no crida cap IA. Munta un prompt que el docent copia a Copilot, Gemini o ChatGPT i enganxa el CSV que torna, amb vista prèvia i importació. Camps: nom, nivell, tema, idioma (sense «Valencià»), nombre de preguntes (1–50), tipus, instruccions, documents com a única font, SVG.
- **Kahoot públic**: per URL o UUID, amb avís que és per als Kahoots propis.

## Partida en directe

- **Sala de l'amfitrió** (`/host/?id=`):
  - PIN de 5 xifres, QR (generat per un servei extern, api.qrserver.com) i enllaç `join.html?pin=`;
  - llista de jugadors amb expulsió i readmissió;
  - música de sala.
- **Opcions de la sala**:
  - què es mostra a l'alumnat: preguntes (o mode a cegues), respostes, compte 3-2-1;
  - puntuació: rànquing, ratxa, temps extra en preguntes compostes, mode fantasma;
  - preguntes i respostes aleatòries, temps fix;
  - noms escrits o aleatoris;
  - mode: «En directe» o «Al seu ritme»;
  - avanç: manual o automàtic de 3 a 20 s;
  - opcions avançades de reconnexió.
- **Projector**: pregunta amb formes i colors, comptador de respostes, pausa, +15 s, saltar, estat de cada alumne (🔥 ratxa, ✋ mà alçada, ⚠ fora de la pestanya), gràfica de resultats i rànquing animat.
- **Mòbil de l'alumnat**: respostes, mà alçada, eixir, 🔊 lectura en veu alta, retroacció correcte/incorrecte/parcial, Top 10.
- **Puntuació**: fins a 1000 punts segons el temps que queda, ratxa de +50 a +250, crèdit parcial; les enquestes no puntuen.
- **Final**: podi, informe CSV (resum i detall per pregunta), guardat 6 h, o 90 dies a Partides si tens compte. No hi ha equips.

## Altres modes

- **Al seu ritme**: cada alumne avança sol. Sobreviu a reinicis si la partida l'ha creada un docent amb compte. Té Time Attack.
- **Deures** (amb compte):
  - configuració: data límit (fins a 30 dies), intents, quin intent compta, temps, mostrar la correcta, barrejar;
  - es comparteix amb un enllaç `/homework/?code=`; l'alumne rep un codi de recuperació;
  - resultats per alumne i per pregunta, i CSV;
  - les preguntes queden copiades en crear el deure.
- **Solo** (`/solo/`): catàleg públic, opcions de partida, fantasma, Time Attack, rànquing arcade (3 lletres) en els públics. Amb `?scorm=1` es pot incrustar.
- **Targetes** (`?mode=cards`): repàs amb progrés guardat al navegador, «Només les no sabudes».
- **Multijugador local**: de 2 a 4 jugadors en una sola pantalla.

## Integracions

- **Commons**: xip de compte (la identitat d'alumnat està desactivada).
- **Banc de recursos**: `/api/public-quizzes`.
- **Aules**: XML de Moodle, GIFT, SCORM (nota amb aprovat al 50 %). No hi ha LTI. Només es pot incrustar `/solo/?scorm=1`.
- **Idiomes de la interfície**: 10 (va, ca, es, en, fr, de, it, pt, bg, ar). El que falta en valencià ix en català.

## Privacitat

- L'alumnat no es registra.
- Informes en disc durant 6 h; historial de 90 dies per als docents.
- Deures: nom, hash del codi de recuperació i respostes, fins que el docent els esborra.
- Cookies només per al docent i per als quizzes anònims (24 h).
- Tercers: api.qrserver.com (QR), cdn.jsdelivr.net (exportacions), youtube-nocookie, create.kahoot.it (en importar).

## Diferències amb Kahoot

**Avantatges**
- Programari lliure (AGPL).
- Sense comptes per a l'alumnat, i es pot jugar sense compte de docent.
- Gratuït i sense topall de jugadors en directe.
- Més tipus de pregunta.
- Deures, solo, targetes i multijugador local.
- Importació i exportació amb Aules (GIFT, XML de Moodle, SCORM).
- PDF, DOCX i ODT per a l'ús en paper.
- Lectura en veu alta i mode a cegues.

**Inconvenients**
- No es poden pujar imatges.
- No hi ha àudio ni equips.
- Com a màxim 4 opcions.
- Una partida en directe es perd si es reinicia el servidor.

## Rutes i selectors per a gravar (Playwright)

| Flux | Ruta | Selectors clau |
|---|---|---|
| Biblioteca | `/create/` | `#library-create`, `#library-search`, `#library-sort`, `#filter-mine`; botons amb `title` |
| IA | `/create/` → `#ia-box` | `#ia-tema`, `#ia-nivel`, `#ia-num`, `#ia-generate`, `#ia-copy`, `#ia-csv`, `#ia-preview`, `#ia-upload` |
| Importar | `#csv-import` | `#csv-file`, `#kahoot-url` |
| Editor | `/create/quiz-creator/` | `#name`, `#tags`, `#visibility`, `#qN`, `#typeN`, `#Na1..4`, `#correctN`, `#timeN` |
| Sala de l'amfitrió | `/host/?id=` | `#gamePinText`, `#opt-*`, `#start` |
| Projector | iframe `#host-game-frame` | `#rankingNextBtn`, `#skipQButton`, `#downloadReportBtn` |
| Alumnat | `/join.html?pin=` | `#pinModalInput`, `#pinModalSubmit`, `#icon-picker button`, `#name`, `#joinButton` |
| Jugador | `/player/game/` | `#answerGrid button`, `#message`, `#raiseHandBtn`, `#ttsButton` |
| Al seu ritme | `/host/self-paced/` | `#spList`, `#spEndBtn`, `#spNextBtn` |
| Deures | `/create/homework/?quiz=` | `#hwFDeadline`, `#hwFAttempts`, `#hwCreateBtn`, `#hwCopyBtn` |
| Solo | `/solo/?id=` | `#question-count`, `#start-btn` |
| Targetes | `?mode=cards` | `#cards-start-all`, `#flashcard` |

Per a una partida real calen dos contextos de navegador (amfitrió i alumne). Els tests de Playwright del repo usen un Socket.IO fals: serveixen de guia, però no per a gravar.

## Per comprovar a mà

1. L'avanç automàtic i els noms aleatoris (la documentació diu que no hi són, però el codi sí que els té).
2. La icona dels deures (📑 a la interfície, 📚 al manual).
3. «Al seu ritme» o «A son ritme».
4. En 2.1.0, un quiz nou desat amb sessió perd l'idioma, la llicència i la descripció.
5. El generador IA no té «Valencià».
6. Vídeo MP4 o Vimeo amb la CSP actual.
7. L'error de la segona reconnexió (issue #23).
8. Si un docent normal veu Partides i Deures.
9. El QR en xarxes de centre amb filtres.
10. Cadenes de la interfície en `va` que cauen al català.
11. Obrir els deures des d'Aules (en una pestanya nova).
12. Retenció dels deures i política de privacitat.
