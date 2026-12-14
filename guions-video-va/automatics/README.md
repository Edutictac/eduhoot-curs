# Gravació automàtica dels vídeos

Scripts per a gravar els vídeos del curs sobre EduHoot (Stage, amb l'aspecte de producció).

- `grava_eduhoot.py`: gravador (Playwright + ffmpeg + veu Matxa-TTS). Accepta diverses parts de sessió separades per `+` i un segon context de mòbil que es mostra a pantalla partida.
- `genera.py` i `defs.py`: generen els JSON `guioN-va.json` a partir dels guions `guio-*.md` (`python3 defs.py 1-1 2-1 …`).
- `eduhoot_helpers.py`: funcions auxiliars (jugadors de fons, informes, importació, Aules, PDF…).
- `diapos/`: diapositives dels vídeos 0 i 6.1.

Tot el que és específic de l'entorn (usuari, contrasenya, sessions, identificadors d'Aules, fitxers de proves) es llig de variables d'entorn: `EDUHOOT_USUARI`, `EDUHOOT_PASS` (entrada de `pass`), `EDUHOOT_QUIZ`, `EDUHOOT_FITXERS`, `EDUHOOT_DIAPOS`, `EDUHOOT_AULES`, `EDUHOOT_AULES_CURS`, `EDUHOOT_AULES_GIFT`, `EDUHOOT_AULES_XML`, `EDUHOOT_TMP`. Mai no hi ha secrets ni dades internes al repositori.
