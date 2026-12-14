# AGENTS.md · eduhoot-curs

Curs obert per al professorat sobre EduHoot (https://eduhoot.edutictac.es). Està publicat en https://eduhoot.edutictac.es/curs/ com a pàgines estàtiques generades amb `build.py`.

## Normes

- **Llengües:** el valencià és la llengua de partida (`contenido/mN.va.md`). El castellà (`mN.es.md`) es fa quan el valencià està aprovat, i les dues versions han d'anar alineades. Valencià normatiu amb les formes del curs (este, servix, ix) i tuteig al lector. Escriu «qüestionari», no «quiz», excepte quan cites literals de la interfície. Escriu «retroalimentació» sencer.
- **Literals de la interfície:** els noms de botons i opcions entre «» o en **negreta** han de coincidir amb EduHoot 2.2.0 en valencià. Comprova'ls en Stage abans de canviar-los.
- **Blocs:** `<!-- @presentacio -->`, `<!-- @practica -->`, `<!-- @autoavaluacio -->`, `<!--video-N.N-->` i `<!--autoavaluacio-mN-->` són marques per al generador de la web. No les esborres.
- **Guions:** el `.md` porta les indicacions de gravació (`NO LLEGIR`, `[MOSTRAR]`) i el `.txt` es regenera a partir del `.md`: el text de davall de «## Guió», sense les línies `[MOSTRAR`. No edites el `.txt` a mà.
- **Captures i vídeos:** es fan en Stage amb un compte docent de demostració. Cap dada real: alumnat fictiu, enllaç i QR de Stage tapats, bàner de Stage amagat.
- **Dades internes:** el repo és públic. No hi poses IP, usuaris de servidor, rutes internes, rutes de gestors de contrasenyes, noms de comptes reals ni identificadors de cursos d'Aules.
- **Remots:** GitHub `Edutictac/eduhoot-curs` (origin) i Forgejo `Edutictac/eduhoot-curs`. El push va als dos.
- **Registre de canvis:** cada canvi que es publique en la web o en PeerTube s'anota en `CHANGELOG.md` (en valencià, els més nous a dalt; secció «Pendent» al principi). Si afecta el professorat, afig-ho també a `contenido/novetats.va.md` i `novetats.es.md` (llenguatge senzill, sense detalls tècnics, mateixos títols `##` en les dues llengües).
- **Versió d'EduHoot:** `comprova/referencia.json` diu amb quina versió està d'acord el curs. Quan actualitzes el curs a una versió nova, torna a crear-la (`python3 comprova/comprova_eduhoot.py --referencia <entorn>`) en el mateix commit.
