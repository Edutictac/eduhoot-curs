# EduHoot a l'aula · curs obert

Curs obert, en línia i al teu ritme, per a aprendre a usar EduHoot a classe: **https://eduhoot.edutictac.es/curs/** (detecta la llengua del navegador). Bilingüe (valencià / castellà), amb vídeos en valencià i veu sintètica. No té inscripció, comptes, tasques puntuades ni seguiment: cada mòdul té apunts, vídeos, una pràctica i un qüestionari d'autoavaluació en EduHoot, en el mode individual.

**Estat (14-12-2026):** curs publicat i obert als cercadors. Els set mòduls estan en valencià i en castellà, amb 38 de les 39 captures, 10 dels 11 vídeos (en PeerTube) i les 14 autoavaluacions (en EduHoot). Falten el vídeo 3.1 i la captura de Copilot del M3, que es mostren com a «en preparació».

| Mòdul | Contingut | Temps orientatiu | Vídeos |
|---|---|---|---|
| M0. Benvinguda | Què és EduHoot, en què es diferencia de Kahoot, privacitat, com està organitzat el curs | 30 min | 0 |
| M1. La primera partida | Llançar un qüestionari públic sense compte: sala, PIN, opcions, entrada de l'alumnat, rànquing i informe | 1 h 30 min | 1.1, 1.2 |
| M2. Crear el teu qüestionari | Compte EduTicTac, biblioteca, creador, els 8 tipus de pregunta, imatge i vídeo, visibilitat | 2 h | 2.1, 2.2 |
| M3. Importar i generar amb IA | Generador IA en tres passos, revisió crítica, CSV, GIFT i XML de Moodle, Kahoot propis | 2 h | 3.1, 3.2 |
| M4. Més enllà del directe | Al seu ritme, deures, mode individual, targetes de repàs, multijugador | 1 h 30 min | 4.1, 4.2 |
| M5. Resultats, Aules i paper | Partides i informes, exportar a Aules (XML i SCORM), PDF, DOCX i ODT, mode paper | 1 h 30 min | 5.1 |
| M6. Bones preguntes i inclusió | Qualitat de les preguntes, retroalimentació a l'aula, accessibilitat, DUA, privacitat | 1 h | 6.1 |

Total: unes 10 hores.

## Fitxers

- `estudi-eduhoot.md`: estudi funcional d'EduHoot 2.1 i 2.2 (base del curs). Rutes, selectors i dubtes per comprovar.
- `contenido/mN.va.md` i `contenido/mN.es.md`: text de cada mòdul en valencià i en castellà. Les captures són en valencià; el text en castellà usa els literals de la interfície en castellà.
- `guions-video-va/`: guions dels vídeos. El `.md` porta les indicacions de gravació (`[MOSTRAR]`, `NO LLEGIR`); el `.txt` serà el text per a la veu.
- `captures.md`: llista de captures, amb el nom del fitxer i què s'ha de marcar.
- `imatges/`: captures dels mòduls (PNG comprimides amb pngquant).
- `autoavaluacions/`: preguntes de les autoavaluacions (`preguntes.py`, VA i ES juntes) i generador dels CSV d'importació (`genera_csv.py`). Vegeu el seu `README`.
- `build.py`: generador de la web estàtica (`build/web/`, fora de git) a partir de `contenido/`, `imatges/` i `web/`. `python3 build.py --check` comprova la paritat VA/ES i avisa del que falta. Vegeu `web/README.md`.
- `web/`: full d'estil i identificadors dels vídeos (`videos.json`) i de les autoavaluacions (`autoavaluacions.json`).
- `CHANGELOG.md`: registre de canvis del curs. Afig-hi una línia en cada canvi que es publique.
- `contenido/novetats.va.md` i `novetats.es.md`: la pàgina «Novetats» de la web, per al professorat.
- `comprova/`: comprovació diària de si el curs continua d'acord amb EduHoot (literals de la interfície i identificadors dels vídeos). Vegeu el seu `README`.
- `deploy/`: `publica.sh`, que genera la web i la publica en el servidor amb versions i marxa enrere. Vegeu `deploy/README.md`.

## Decisions

- **Versió:** el curs descriu EduHoot **2.2.0**. Es grava a Stage (`eduhoot-stage.edutictac.es`) amb un compte docent de demostració. Cal tapar l'enllaç i el QR de Stage i amagar el bàner amb F9.
- **Publicació:** https://eduhoot.edutictac.es/curs/, pàgines estàtiques servides pel nginx, generades des d'este repo. Indexable des del 14-12-2026.
- **Autoavaluació:** un qüestionari d'EduHoot per mòdul i llengua (14 en total), en el mode individual (`/solo/?id=`). Estan creats en producció amb el compte de demostració, **per enllaç** (no ixen en el catàleg), amb còpia permesa, etiqueta `curs-eduhoot` i llicència CC BY-SA 4.0.
- **Vídeos:** en https://videos.edutictac.es, públics, CC BY-SA 4.0, amb subtítols en valencià opcionals (no cremats), dins de la llista «[Curs d'EduHoot](https://videos.edutictac.es/w/p/vw5914cB5PMfwtR8APNU2R)». De moment només n'hi ha en valencià; les pàgines en castellà mostren el vídeo valencià.
- **Errors d'EduHoot trobats en preparar el curs:** issues https://github.com/Edutictac/EduHoot/issues/40 i https://github.com/Edutictac/EduHoot/issues/41. Es va gravar amb la 2.2.0 tal com està: quan es corregisquen, s'actualitzaran els vídeos afectats.
- **Llicència del curs:** CC BY-SA 4.0 (decidit el 13-12-2026). Vegeu `LICENSE`.

## Pendent

1. Vídeo 3.1 (generador IA amb Copilot) i captura `m3-copilot-csv`: cal la sessió de Copilot amb compte educatiu. Després, pujar el vídeo a la llista, posar-lo en `web/videos.json` i tornar a publicar.
2. Revisió dels textos i de les preguntes d'autoavaluació.
3. Retocs coneguts dels vídeos: 2.2 (falta el tros del mòbil), 4.2 («Repetir les no sabudes» no es veu bé), 3.2 (botó del navegador en anglés), 0 (sense portada).
4. Vídeos en castellà.
5. Actualitzar els vídeos quan es corregisquen els errors de les issues #40 i #41.

## Vídeos

| Vídeo | Mòdul | Guió | Duració | Tipus i estat |
|---|---|---|---|---|
| 0 · Benvinguda al curs | M0 | `guio-0-presentacio.md` | 2:07 | Diapositives + plans · publicat |
| 1.1 · La sala: el PIN i les opcions | M1 | `guio-1-1-la-sala.md` | 3:08 | Demostració · publicat |
| 1.2 · Una partida de principi a fi | M1 | `guio-1-2-una-partida.md` | 3:26 | Docent + mòbil · publicat |
| 2.1 · Entrar i crear el teu qüestionari | M2 | `guio-2-1-crear-questionari.md` | 3:28 | Demostració · publicat |
| 2.2 · Els tipus de pregunta, les imatges i els vídeos | M2 | `guio-2-2-tipus-de-pregunta.md` | 3:03 | Demostració · publicat |
| 3.1 · Generar un qüestionari amb IA i revisar-lo | M3 | `guio-3-1-generador-ia.md` | 6–7 min | EduHoot + Copilot · pendent (cal la sessió de Copilot) |
| 3.2 · Importar les preguntes que ja tens | M3 | `guio-3-2-importar.md` | 2:05 | EduHoot + Aules · publicat |
| 4.1 · Al seu ritme i deures | M4 | `guio-4-1-al-seu-ritme-i-deures.md` | 2:54 | Docent + mòbil · publicat |
| 4.2 · A soles, targetes i multijugador | M4 | `guio-4-2-a-soles-targetes-multijugador.md` | 2:13 | Demostració · publicat |
| 5.1 · Resultats, Aules i paper | M5 | `guio-5-1-resultats-aules-paper.md` | 3:03 | EduHoot + Aules · publicat |
| 6.1 · Bones preguntes i inclusió | M6 | `guio-6-1-bones-preguntes-i-inclusio.md` | 2:57 | Diapositives + plans · publicat |

Els vídeos gravats viuen fora de git (`build/videos/`) i es graven amb els scripts de `guions-video-va/automatics/` (vegeu el `README` d'eixa carpeta). Tots estan en la llista [Curs d'EduHoot](https://videos.edutictac.es/w/p/vw5914cB5PMfwtR8APNU2R) i els seus identificadors, en `web/videos.json`.

Com en el curs d'IA, els vídeos no porten cap número dins: la numeració només apareix en les pàgines del curs.

## Llicència

El contingut del curs (textos, guions, captures i vídeos) es publica amb la llicència [Creative Commons Reconeixement-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.ca). EduHoot és programari lliure amb llicència AGPL-3.0.
