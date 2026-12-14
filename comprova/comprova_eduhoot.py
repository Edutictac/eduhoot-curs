#!/usr/bin/env python3
"""Comprova si el curs continua d'acord amb la versió d'EduHoot que està publicada.

Llig la versió (`/api/version`), les pàgines i els scripts públics d'EduHoot (amb les traduccions),
i mira si hi continuen:
  - els literals de la interfície que cita el curs entre «» (contenido/mN.va.md i mN.es.md);
  - els identificadors (#id) que usen els scripts de gravació dels vídeos (guions-video-va/automatics/).

Només es vigilen els literals i identificadors que existien en la versió de referència
(`referencia.json`): així no salten els «» que no són de la interfície (exemples, noms de qüestionaris).

Ús:
  comprova_eduhoot.py                      comprova producció i Stage; informe en text
  comprova_eduhoot.py --json FITXER        a més, escriu l'informe en JSON
  comprova_eduhoot.py --entorn stage       només un entorn (prod o stage)
  comprova_eduhoot.py --referencia stage   torna a crear referencia.json a partir d'eixe entorn
                                           (fes-ho després d'actualitzar el curs a una versió nova)
Eixida: 0 sense diferències, 1 amb diferències, 2 si no s'ha pogut comprovar.
"""
import argparse
import html
import json
import re
import sys
import urllib.request
import warnings
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

BASE = Path(__file__).resolve().parent.parent
REF = Path(__file__).resolve().parent / "referencia.json"
ENTORNS = {"prod": "https://eduhoot.edutictac.es", "stage": "https://eduhoot-stage.edutictac.es"}
PAGINES = ["/", "/inicio/", "/create/", "/create/quiz-creator/", "/create/quiz/", "/create/homework/",
           "/create/partidas/", "/host/", "/host/game/", "/host/self-paced/", "/player/", "/player/game/",
           "/player/self-paced/", "/solo/", "/homework/", "/multiplayer/", "/join.html"]
LITERAL = re.compile(r"«([^»\n]{2,80})»")
SELECTOR = re.compile(r"""["'](#[A-Za-z][A-Za-z0-9_-]{2,})""")
UA = {"User-Agent": "eduhoot-curs-comprova/1.0"}


def baixa(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def normalitza(t):
    t = html.unescape(t).replace("…", "...").replace("’", "'").replace(" ", " ")
    return re.sub(r"\s+", " ", t).casefold()


def corpus(base):
    """Text de les pàgines i dels scripts propis d'EduHoot, amb les seqüències d'escapament de JS resoltes."""
    versio = json.loads(baixa(base + "/api/version"))
    trossos, scripts = [], set()
    for p in PAGINES:
        try:
            h = baixa(base + p)
        except Exception:
            continue
        trossos.append(h)
        for src in re.findall(r'<script[^>]+src="([^"]+)"', h):
            u = urljoin(base + p, src)
            if u.startswith(base):
                scripts.add(u.split("?")[0])
    if not trossos:
        raise RuntimeError(f"no s'ha pogut baixar cap pàgina de {base}")
    for u in sorted(scripts):
        try:
            js = baixa(u)
        except Exception:
            continue
        trossos.append(js)
        try:   # seqüències d'escapament (à, \') dins de les cadenes de les traduccions
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                trossos.append(js.encode("latin-1", "backslashreplace").decode("unicode_escape"))
        except Exception:
            pass
    text = "\n".join(trossos)
    return versio, len(scripts), text, normalitza(text)


def literals():
    """{literal: [fitxer, …]} dels «» de les fonts del curs."""
    out = {}
    for f in sorted((BASE / "contenido").glob("m*.*.md")):
        for lit in LITERAL.findall(f.read_text(encoding="utf-8")):
            out.setdefault(lit.strip(), set()).add(f.name)
    return {k: sorted(v) for k, v in out.items()}


def selectors():
    """{id: [fitxer, …]} dels #id que usen els scripts de gravació."""
    out = {}
    d = BASE / "guions-video-va" / "automatics"
    for f in sorted(list(d.glob("*.py")) + list(d.glob("*.json"))):
        for s in SELECTOR.findall(f.read_text(encoding="utf-8")):
            out.setdefault(s[1:], set()).add(f.name)
    return {k: sorted(v) for k, v in out.items()}


def te_id(text, i):
    e = re.escape(i)
    return re.search(rf"""id=["']{e}["']|getElementById\(\s*["']{e}["']|\.id\s*=\s*["']{e}["']|["']#{e}\b""", text) is not None


def comprova(entorn, ref):
    versio, nscripts, text, norm = corpus(ENTORNS[entorn])
    lits, sels = literals(), selectors()
    falten_l = {l: lits[l] for l in ref["literals"] if l in lits and normalitza(l) not in norm}
    falten_s = {s: sels[s] for s in ref["ids"] if s in sels and not te_id(text, s)}
    return {"entorn": entorn, "url": ENTORNS[entorn], "versio": versio.get("version"), "tag": versio.get("tag"),
            "scripts": nscripts, "literals_vigilats": sum(1 for l in ref["literals"] if l in lits),
            "ids_vigilats": sum(1 for s in ref["ids"] if s in sels),
            "literals_que_falten": falten_l, "ids_que_falten": falten_s}


def crea_referencia(entorn):
    versio, _, text, norm = corpus(ENTORNS[entorn])
    lits = sorted(l for l in literals() if normalitza(l) in norm)
    ids = sorted(s for s in selectors() if te_id(text, s))
    REF.write_text(json.dumps({"entorn": entorn, "versio": versio.get("version"), "tag": versio.get("tag"),
                               "data": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                               "literals": lits, "ids": ids}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"referència creada amb {entorn} {versio.get('version')} ({versio.get('tag')}): "
          f"{len(lits)} literals i {len(ids)} identificadors vigilats")


def tupla(v):
    return tuple(int(x) for x in re.findall(r"\d+", v or "0"))


def text_informe(r, ref):
    anterior = tupla(r["versio"]) < tupla(ref["versio"])
    linies = [f"{r['entorn']}: EduHoot {r['versio']} ({r['tag']}) · {r['literals_vigilats']} literals i "
              f"{r['ids_vigilats']} identificadors vigilats"
              + (f" · versió ANTERIOR a la del curs ({ref['versio']})" if anterior else "")]
    ja, ix, ex = ("encara no", "ix", "existix") if anterior else ("ja no", "ix", "existix")
    for l, fs in r["literals_que_falten"].items():
        linies.append(f"  - literal «{l}» {ja} {ix} en la interfície (en {', '.join(fs)})")
    for s, fs in r["ids_que_falten"].items():
        linies.append(f"  - identificador #{s} {ja} {ex} (scripts de vídeo: {', '.join(fs)})")
    if not r["literals_que_falten"] and not r["ids_que_falten"]:
        linies.append("  sense diferències")
    return "\n".join(linies)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--entorn", choices=list(ENTORNS))
    ap.add_argument("--json")
    ap.add_argument("--referencia", choices=list(ENTORNS))
    a = ap.parse_args()
    try:
        if a.referencia:
            crea_referencia(a.referencia)
            return 0
        ref = json.loads(REF.read_text(encoding="utf-8"))
        res = [comprova(e, ref) for e in ([a.entorn] if a.entorn else list(ENTORNS))]
    except Exception as e:
        print(f"ERROR: no s'ha pogut comprovar: {e.__class__.__name__}: {e}", file=sys.stderr)
        return 2
    print(f"Referència: EduHoot {ref['versio']} ({ref['tag']}, {ref['data']})")
    for r in res:
        r["anterior_a_la_referencia"] = tupla(r["versio"]) < tupla(ref["versio"])
        print(text_informe(r, ref))
    if a.json:
        Path(a.json).write_text(json.dumps({"referencia": {k: ref[k] for k in ("versio", "tag", "data")},
                                            "entorns": res}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if any(r["literals_que_falten"] or r["ids_que_falten"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
