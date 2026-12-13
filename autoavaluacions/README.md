# Autoavaluacions

Un qüestionari d'EduHoot per mòdul (M0–M6), en valencià i en castellà, que es fa en el mode individual (`/solo/?id=…`).

- `preguntes.py`: les preguntes, amb el valencià i el castellà junts. En les preguntes amb opcions, les primeres són les correctes.
- `genera_csv.py`: genera `mN.va.csv` i `mN.es.csv` en el format d'importació d'EduHoot. Les opcions es barregen sempre igual.
- Els qüestionaris estan creats en eduhoot.edutictac.es, **per enllaç** (no ixen en el catàleg), amb còpia permesa, etiqueta `curs-eduhoot` i llicència CC BY-SA 4.0. Els identificadors són en `web/autoavaluacions.json`.

Per a canviar una pregunta: edita `preguntes.py`, torna a generar els CSV i actualitza el qüestionari en EduHoot (editant-lo en el creador o tornant-lo a importar). Si en canvies l'identificador, actualitza `web/autoavaluacions.json` i torna a publicar la web.
