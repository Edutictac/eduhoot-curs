# Registre de canvis

Canvis del curs obert «EduHoot a l'aula» (https://eduhoot.edutictac.es/curs/). Els més nous, a dalt. Format inspirat en [Keep a Changelog](https://keepachangelog.com/ca/1.1.0/).

## [Pendent]

- Vídeo 3.1 (generar un qüestionari amb IA) i captura de Copilot del M3.
- Vídeos en castellà.
- Retocs dels vídeos 0, 2.2, 3.2 i 4.2, i actualització dels vídeos quan es corregisquen les issues #40 i #41 d'EduHoot.

## 2026-12-14 · Publicació

### Afegit
- **Autoavaluacions:** 14 qüestionaris d'EduHoot (un per mòdul, en valencià i en castellà), en el mode individual, per enllaç, amb còpia permesa i CC BY-SA 4.0. Les preguntes són en `autoavaluacions/` i es generen com a CSV d'importació.
- **Vídeos:** 10 dels 11 vídeos en PeerTube, públics, CC BY-SA 4.0, amb subtítols en valencià opcionals, en la llista «Curs d'EduHoot». Incrustats en la pàgina de cada mòdul.
- Scripts de gravació automàtica dels vídeos (`guions-video-va/automatics/`).
- Este registre de canvis.
- Comprovació automàtica amb EduHoot (`comprova/`): detecta literals de la interfície i identificadors dels vídeos que canvien en una versió nova, amb referència EduHoot 2.2.0.
- La pàgina «Novetats» explica la comprovació automàtica.
- Pàgina «Novetats» en la web (`contenido/novetats.va.md` i `.es.md`), enllaçada des de la capçalera i la portada.

### Canviat
- Guions 1.1, 1.2 i 2.2 ajustats a la gravació real (lectura de l'adreça, resposta equivocada, qüestionari de demostració).
- La web ja es pot indexar en els cercadors.
- README actualitzat amb l'estat del curs, els fitxers nous i els pendents.

### Corregit
- Els reproductors demanaven els subtítols amb el codi `va`; PeerTube els guarda amb `ca`.

## 2026-12-13 · Primera versió

### Afegit
- Estudi funcional d'EduHoot 2.1 i 2.2 (`estudi-eduhoot.md`).
- Set mòduls (M0–M6) en valencià i en castellà, i onze guions de vídeo.
- 38 captures marcades de Stage i d'un curs de proves d'Aules.
- Comprovació de l'exportació a Aules: l'XML de Moodle s'importa (amb dos errors comunicats en la issue #40) i la nota del paquet SCORM arriba al qualificador.
- Generador de la web estàtica (`build.py`) amb selector de llengua, índex per pàgina, vídeos i autoavaluacions.
- Script de publicació amb versions i marxa enrere (`deploy/publica.sh`).
- Web publicada en https://eduhoot.edutictac.es/curs/ (sense indexar).
- Llicència CC BY-SA 4.0.
