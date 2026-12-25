#!/usr/bin/env python
"""RDF/XML copies of the ontology modules and the reference documentation (WIDOCO).
  python iado/scripts/make_docs.py [--widoco JAR]
Run from the folder above iado/, in the environment of check_iado.py (it needs owlready2's HermiT.jar, which
holds the OWL API, and Java 17 or later).
1. Every iado/ontology/*.ttl is written as iado/ontology/*.owl (RDF/XML, by the OWL API; prefixes and
   owl:imports kept, imports resolved to the local files, nothing fetched). Each copy is then compared with
   its source axiom by axiom (scripts/java/SameAxioms.java); the script stops if an axiom differs. The OWL API
   adds a declaration of the datatypes it meets (such as xsd:date), which changes no meaning.
2. The core and the nine domain modules are merged into one file without imports, under the header of
   iado.ttl (its description also given as dct:abstract, which WIDOCO shows as the abstract), and WIDOCO (run locally, never with -oops; title, authors, abstract, description and citation from docs/widoco.properties; the empty References section is dropped) writes the reference pages to iado/docs/reference/.
   The alignments (iado-align.ttl) are not included; they are listed in the explorer.
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

import owlready2
import rdflib
from rdflib.namespace import DCTERMS as DCT, OWL, RDF

HERMIT_JAR = os.path.join(os.path.dirname(owlready2.__file__), "hermit", "HermiT.jar")
JAVA = "iado/scripts/java"
OUT_DOCS = "iado/docs/reference"
CONF = "iado/docs/widoco.properties"   # title, authors, licence, versions and citation for the pages
TOP = rdflib.URIRef("https://w3id.org/iado")


def java(cls, *args):
    r = subprocess.run(["java", "-cp", HERMIT_JAR, f"{JAVA}/{cls}.java", *args], capture_output=True, text=True,
                       timeout=900)
    if r.returncode != 0:
        sys.exit(f"{cls} failed:\n{r.stderr[-2000:]}")
    return r.stdout


def ontology_iri(path):
    g = rdflib.Graph().parse(path)
    return next(iter(g.subjects(RDF.type, OWL.Ontology)))


def rdfxml_copies():
    ttls = sorted(glob.glob("iado/ontology/*.ttl"))
    mapping = [f"{ontology_iri(t)}={os.path.abspath(t)}" for t in ttls]
    for t in ttls:
        owl = t[:-4] + ".owl"
        java("ToRdfXml", t, owl, *mapping)
        report = java("SameAxioms", t, owl).strip()
        print(report)
        first = report.splitlines()[0]
        if "only in ttl 0;" not in first or not first.endswith("imports: true"):
            sys.exit(f"{owl} does not hold the same axioms as {t}")
        extra = [l for l in report.splitlines()[1:] if not l.strip().startswith("+ Declaration(Datatype(")]
        if extra:
            sys.exit(f"{owl} adds axioms beyond datatype declarations:\n" + "\n".join(extra))


def merged_file(path):
    top = rdflib.Graph().parse("iado/ontology/iado.ttl")
    g = rdflib.Graph()
    for p, ns in top.namespaces():
        g.bind(p, ns)
    modules = [f for f in sorted(glob.glob("iado/ontology/iado-*.ttl")) if not f.endswith("iado-align.ttl")]
    for f in modules:
        m = rdflib.Graph().parse(f)
        heads = set(m.subjects(RDF.type, OWL.Ontology))
        for t in m:
            if t[0] not in heads:
                g.add(t)
    for t in top.triples((TOP, None, None)):
        if t[1] != OWL.imports:
            g.add(t)
    for d in top.objects(TOP, DCT.description):   # WIDOCO takes its abstract from dct:abstract
        g.add((TOP, DCT.abstract, d))
    g.serialize(path, format="turtle")
    return len(modules)


def drop_references(out):
    """WIDOCO always writes a References section with placeholder text; IADO has none to list, so drop it."""
    idx = os.path.join(out, "index-en.html")
    t = open(idx, encoding="utf-8").read()
    t2 = re.sub(r'\s*loads\.push\(_ls\("#references","sections/references-en\.html"\)\);', "", t)
    t2 = re.sub(r'\s*<div id="references"></div>', "", t2)
    if t2 == t or "references-en.html" in t2:
        sys.exit("could not remove the References section from the WIDOCO page")
    open(idx, "w", encoding="utf-8").write(t2)
    os.remove(os.path.join(out, "sections", "references-en.html"))


def widoco(jar):
    tmp = tempfile.mkdtemp()
    merged = os.path.join(tmp, "iado-merged.ttl")
    n = merged_file(merged)
    out = os.path.join(tmp, "reference")
    r = subprocess.run(["java", "-jar", jar, "-ontFile", merged, "-outFolder", out, "-confFile", CONF,
                        "-webVowl", "-rewriteAll", "-lang", "en", "-excludeIntroduction"],
                       capture_output=True, text=True, timeout=1800)
    if not os.path.exists(os.path.join(out, "index-en.html")):
        sys.exit("WIDOCO failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    drop_references(out)
    if os.path.isdir(OUT_DOCS):
        shutil.rmtree(OUT_DOCS)
    shutil.copytree(out, OUT_DOCS)
    shutil.rmtree(tmp)
    print(f"WIDOCO: {n} modules merged; pages written to {OUT_DOCS}/index-en.html")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--widoco", default="tools/widoco/widoco-1.4.26-jar-with-dependencies_JDK-17.jar")
    a = ap.parse_args()
    rdfxml_copies()
    if os.path.exists(a.widoco):
        widoco(a.widoco)
    else:
        print(f"WIDOCO jar not found at {a.widoco}: reference pages not rebuilt (use --widoco JAR)")
