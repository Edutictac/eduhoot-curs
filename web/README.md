# web/

Fitxers que usa `build.py` per a generar la web del curs (`build/web/`).

- `estil.css`: full d'estil de totes les pàgines.
- `videos.json`: identificador de PeerTube (UUID o shortUUID) de cada vídeo, per llengua. Els subtítols valencians de PeerTube porten el codi `ca`. Amb `null`, la pàgina mostra «Vídeo en preparació». Si un vídeo no té versió en castellà, la pàgina en castellà usa la valenciana.
- `autoavaluacions.json`: identificador del qüestionari d'EduHoot (producció) de l'autoavaluació de cada mòdul, per llengua. Amb `null`, la pàgina mostra «estarà disponible pròximament».

Exemple: `"1.1": {"va": "a1b2c3d4-…", "es": null}`.
