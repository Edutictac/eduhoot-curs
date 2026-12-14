# Comprovació amb EduHoot

El curs descriu una versió concreta d'EduHoot. Quan EduHoot canvia un botó, un menú o una pantalla, els apunts i els vídeos es poden quedar antics. `comprova_eduhoot.py` ho detecta:

- **Literals de la interfície:** els textos entre «» de `contenido/mN.va.md` i `mN.es.md` han de continuar apareixent en les pàgines i les traduccions públiques d'EduHoot.
- **Vídeos:** els identificadors (`#id`) que usen els scripts de gravació (`guions-video-va/automatics/`) han de continuar existint. Si en falta algun, el vídeo que l'usa probablement s'ha de tornar a gravar.

Només es vigilen els literals i identificadors que existien en la versió de referència (`referencia.json`, ara EduHoot 2.2.0 de Stage). Així no salten els «» que no són de la interfície, com els exemples o els noms de qüestionaris.

## Ús

```
python3 comprova/comprova_eduhoot.py                     # producció i Stage
python3 comprova/comprova_eduhoot.py --entorn prod       # només un entorn
python3 comprova/comprova_eduhoot.py --json informe.json # a més, informe en JSON
python3 comprova/comprova_eduhoot.py --referencia stage  # nova referència
```

Eixida: 0 sense diferències, 1 amb diferències i 2 si no s'ha pogut comprovar. Només usa la biblioteca estàndard de Python i pàgines públiques; no cal cap compte.

Quan el curs s'haja actualitzat a una versió nova d'EduHoot, torna a crear la referència amb l'entorn que tinga eixa versió i fes commit de `referencia.json`.

## Avisos

Un temporitzador local executa la comprovació cada dia. Quan el resultat canvia, envia un avís per Telegram i, si hi ha diferències, obri una issue en este repo. També avisa si la comprovació no es pot fer, i els dilluns envia un senyal de vida si no hi ha hagut canvis.
