# EduHoot a l'aula · curs obert

Curs obert, en línia i al teu ritme, per a aprendre a usar EduHoot a classe. Bilingüe (valencià / castellà), amb vídeos en valencià i veu sintètica. No té inscripció, comptes, tasques puntuades ni seguiment: cada mòdul té apunts, vídeos, una pràctica i un qüestionari d'autoavaluació en EduHoot, en el mode individual.

**Estat (13-12-2026):** esborrany dels mòduls en valencià i en castellà, i dels guions. Fetes 38 de les 39 captures (`imatges/`). Falten la captura de Copilot, els vídeos, els qüestionaris d'autoavaluació i la pàgina web.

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

## Decisions

- **Versió:** el curs descriu EduHoot **2.2.0**. Es grava a Stage (`eduhoot-stage.edutictac.es`) amb un compte docent de demostració. Cal tapar l'enllaç i el QR de Stage i amagar el bàner amb F9.
- **Publicació:** `eduhoot.edutictac.es/curs/`, pàgines estàtiques servides pel nginx. Les fonts passaran al repo d'EduHoot quan es munte la web.
- **Autoavaluació:** un qüestionari públic d'EduHoot per mòdul, en el mode individual (`/solo/?id=`), creat a producció quan s'hi publique la 2.2.0.
- **Errors trobats en l'estudi:** issue https://github.com/Edutictac/EduHoot/issues/40. Convé tancar els punts 1 (valencià en el generador IA), 2 (QR extern) i 5 (textos `va`) abans de gravar.
- **Llicència del curs:** CC BY-SA 4.0 (decidit el 13-12-2026). Vegeu `LICENSE`.

## Pendent

1. Revisió dels textos en valencià.
2. La captura que falta: `m3-copilot-csv` (Copilot amb compte educatiu).
3. Gravar els 11 vídeos i publicar-los a PeerTube (no llistats fins que el curs s'obri).
4. Crear els qüestionaris d'autoavaluació a producció.
5. Generador de la web (`build.py` → HTML estàtic amb selector VA/ES) i configuració del nginx per a `/curs/`.

## Vídeos

| Vídeo | Mòdul | Guió | Duració | Tipus i estat |
|---|---|---|---|---|
| 0 · Benvinguda al curs | M0 | `guio-0-presentacio.md` | 2:07 | Diapositives + plans · gravat, pendent d'OK |
| 1.1 · La sala: el PIN i les opcions | M1 | `guio-1-1-la-sala.md` | 3:08 | Demostració · gravat, pendent d'OK |
| 1.2 · Una partida de principi a fi | M1 | `guio-1-2-una-partida.md` | 3:26 | Docent + mòbil · gravat, pendent d'OK |
| 2.1 · Entrar i crear el teu qüestionari | M2 | `guio-2-1-crear-questionari.md` | 3:28 | Demostració · gravat, pendent d'OK |
| 2.2 · Els tipus de pregunta, les imatges i els vídeos | M2 | `guio-2-2-tipus-de-pregunta.md` | 3:03 | Demostració · gravat, pendent d'OK |
| 3.1 · Generar un qüestionari amb IA i revisar-lo | M3 | `guio-3-1-generador-ia.md` | 6–7 min | EduHoot + Copilot · pendent (cal la sessió de Copilot) |
| 3.2 · Importar les preguntes que ja tens | M3 | `guio-3-2-importar.md` | 2:05 | EduHoot + Aules · gravat, pendent d'OK |
| 4.1 · Al seu ritme i deures | M4 | `guio-4-1-al-seu-ritme-i-deures.md` | 2:54 | Docent + mòbil · gravat, pendent d'OK |
| 4.2 · A soles, targetes i multijugador | M4 | `guio-4-2-a-soles-targetes-multijugador.md` | 2:13 | Demostració · gravat, pendent d'OK |
| 5.1 · Resultats, Aules i paper | M5 | `guio-5-1-resultats-aules-paper.md` | 3:03 | EduHoot + Aules · gravat, pendent d'OK |
| 6.1 · Bones preguntes i inclusió | M6 | `guio-6-1-bones-preguntes-i-inclusio.md` | 2:57 | Diapositives + plans · gravat, pendent d'OK |

Els vídeos gravats viuen fora de git (`build/videos/`) i es graven amb els scripts de `guions-video-va/automatics/` (vegeu el `README` d'eixa carpeta).

Com en el curs d'IA, els vídeos no porten cap número dins: la numeració només apareix en les pàgines del curs.

## Llicència

El contingut del curs (textos, guions, captures i vídeos) es publica amb la llicència [Creative Commons Reconeixement-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/deed.ca). EduHoot és programari lliure amb llicència AGPL-3.0.
