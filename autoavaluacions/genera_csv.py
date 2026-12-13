#!/usr/bin/env python3
"""Genera els CSV d'autoavaluació (mN.va.csv i mN.es.csv) a partir de preguntes.py.

Ús: python3 autoavaluacions/genera_csv.py
Les opcions es barregen sempre igual (mateixa posició de la correcta en VA i ES).
"""
import hashlib
import random
from pathlib import Path

from preguntes import MODULS

DIR = Path(__file__).resolve().parent
CAP = "Tipo;Pregunta;R1;R2;R3;R4;Tiempo;Correcta;URL Imagen;Video;Texto;Numero;Tolerancia"
TEMPS = {"quiz": 30, "multiple": 40, "true-false": 20, "short-answer": 30, "numeric": 30,
         "matching": 60, "order": 60, "poll": 20}
CERT = {"va": ("Vertader", "Fals"), "es": ("Verdadero", "Falso")}


def net(s):
    assert ";" not in s and "\n" not in s, f"caràcter no permés en: {s}"
    return s.strip()


def ordre(m, i, n):
    """Permutació fixa de n elements per a la pregunta i del mòdul m."""
    r = random.Random(int(hashlib.sha256(f"{m}-{i}".encode()).hexdigest(), 16))
    p = list(range(n))
    while True:
        r.shuffle(p)
        if p[0] != 0 or n < 2:   # que la correcta no quede sempre en la primera posició
            return p


def fila(m, i, q, lang):
    t = q["t"]
    c = [t, "", "", "", "", "", str(TEMPS[t]), "", "", "", "", "", ""]
    if t in ("quiz", "multiple", "poll"):
        enun, ops = q[lang]
        c[1] = net(enun)
        if t == "poll":
            perm = list(range(len(ops)))
        else:
            perm = ordre(m, i, len(ops))
        nous = [ops[k] for k in perm]
        for j, o in enumerate(nous):
            c[2 + j] = net(o)
        if t == "quiz":
            c[7] = str(perm.index(0) + 1)
        elif t == "multiple":
            c[7] = ",".join(str(x) for x in sorted(perm.index(k) + 1 for k in range(q["n"])))
    elif t == "true-false":
        c[1] = net(q[lang])
        c[2], c[3] = CERT[lang]
        c[7] = "1" if q["correcta"] else "2"
    elif t == "numeric":
        c[1] = net(q[lang])
        c[11], c[12] = str(q["numero"]), str(q.get("tolerancia", 0))
    elif t == "short-answer":
        enun, formes = q[lang]
        c[1], c[10] = net(enun), "|".join(net(f) for f in formes)
    elif t == "matching":
        enun, parells = q[lang]
        c[1] = net(enun)
        c[10] = "|".join(f"{net(a)}->{net(b)}" for a, b in parells)
    elif t == "order":
        enun, passos = q[lang]
        c[1] = net(enun)
        c[10] = "|".join(net(p) for p in passos)
    return ";".join(c)


def main():
    for m, d in MODULS.items():
        for lang in ("va", "es"):
            files = [CAP] + [fila(m, i, q, lang) for i, q in enumerate(d["preguntes"], 1)]
            (DIR / f"{m}.{lang}.csv").write_text("\n".join(files) + "\n", encoding="utf-8")
        print(m, len(d["preguntes"]), "preguntes")


if __name__ == "__main__":
    main()
