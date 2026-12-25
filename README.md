# IADO: Indian Administrative Documents Ontology

IADO is an OWL 2 DL ontology of the administrative documents that Indian public bodies publish: office
memoranda, office orders, circulars, notifications, letters, public and trade notices, advertisements and
press releases, and their corrigenda and addenda. Version 1.0.0. Namespace `iado:` = `https://w3id.org/iado#`
(persistent IRI `https://w3id.org/iado`). DOI
[10.5281/zenodo.25370872](https://doi.org/10.5281/zenodo.25370872) (always the latest archived version); see
[Citation](#citation) at the end of this page. Release metadata (VoID and DCAT): `iado/void.ttl`.

| folder | what it holds |
|---|---|
| `iado/` | IADO 1.0.0: ontology modules, SPARQL rules, SHACL shapes, competency questions with expected answers, examples, a small knowledge graph, tests, scripts and docs. Start with `iado/README.md` |

The source documents (the PDFs as downloaded, their transcripts, and `files.tsv` with the path, SHA-256 and
source URL of every file) are archived separately on Zenodo as the IADO source corpus. They belong to the bodies
that published them and are not covered by the licences of this repository.

## Implicit revision: four cases from the corpus

Indian administrative orders often set a new rate or ceiling without saying which earlier provision it
replaces. A later order may cite the earlier one, call the old figure "existing", or say nothing at all, but it
rarely states "this provision replaces that one". IADO records each value with its scope (item, group,
conditions, unit, issuer, dates), and rule R5 (`iado/rules/iado-rules.ru`) works out which earlier value a later
one revises. The four cases below come from notices in the source corpus (the document identifiers are those of
its `files.tsv`). We encoded their provisions with the IADO 1.0.0 terms and ran the 1.0.0 rules on them; the
derived links are shown for each case. These cases are not part of the released examples or the
curated knowledge graph.

### 1. Dearness allowance of CSIR Senior Research Associates (CSIR HRDG, 2023-2025)

Five office memoranda of the CSIR Human Resource Development Group raise the dearness allowance of CSIR Senior
Research Associates. Each cites the Department of Expenditure order it follows, never the previous CSIR order.

| CSIR O.M. (corpus id) | issued | effective | text |
|---|---|---|---|
| `csir-a195803c5b` | 19 May 2023 | 1 Jan 2023 | "from existing rate of 38% to 42%" |
| `csir-76eb87bfe2` | 11 Dec 2023 | 1 Jul 2023 | "from existing rate of 42% to 46%" |
| `csir-cdb72d43c8` | 22 Apr 2024 | 1 Jan 2024 | "from existing rate of 46% to 50%" |
| `csir-6c6d7e54a7` | 1 Jan 2025 | 1 Jul 2024 | "from existing rate of 50% to 53%" |
| `csir-18401e6222` | 27 Nov 2025 | 1 Jul 2025 | "from existing rate of 55% to 58%" |

R5 links each rate to the one before it (`revisesValue`) and each provision to its predecessor
(`implicitlyReplaces`): 42 → 46 → 50 → 53 → 58. The rates are kept apart from the Department of Expenditure's
own DA rates, because the issuer and the group differ. The corpus has no CSIR order for the rise from 53% to
55%, so R5 links 58% directly to 53%.

### 2. Emoluments of ICAR research fellows and associates (ICAR, 2019 and 2024)

`icar-959afb5529` holds the ICAR O.M. of 15 October 2024 and, attached to it, the O.M. of 30 July 2019 that it
changes. The 2024 O.M. opens "In partial modification to the ICAR O.M. No. Ag. Edn. 6/27/2014-HRD dated 30th
July, 2019" and gives a table of "Existing Rates" and "Revised Rates". It does not say which of the 2019
provisions the change ends and which stay in force, beyond a general statement that the other terms of the 2019
guidelines "remain same".

| group | 2019 | 2024 |
|---|---|---|
| JRF/SRF pursuing Ph.D. in the ICAR-AU system, years 1-2 / year 3 | Rs 31,000 / 35,000 | Rs 37,000 / 42,000 |
| SRF in ICAR-funded schemes, years 1-2 / year 3 | Rs 31,000 / 35,000 (+ HRA) | Rs 37,000 / 42,000 (+ HRA) |
| RA in ICAR-funded schemes, Master's / Ph.D. | Rs 49,000 / 54,000 (+ HRA) | Rs 61,000 / 67,000 (+ HRA) |

R5 matches the six amounts entry by entry, on group and year of tenure, and derives six `revisesValue` links.
As every amount of the 2019 emoluments provision is revised, the 2024 provision `implicitlyReplaces` it. The
other provisions of the 2019 O.M. (qualifications, service conditions) are not touched, so the 2019 O.M. is not
superseded as a whole.

### 3. Ceilings for furnishing Ministers' offices (Department of Expenditure, 2009 and 2017)

The O.M. of 16 July 2009 (`doe-df9dc0b769`) set ceilings of "Rs. 2 lakhs for furniture & furnishings and Rs. 1
lakh for electrical appliances" for a Minister's office at the residence and "Rs. 6.5 lakhs for furniture &
furnishings and Rs. 1.5 lakhs for electrical and A/C appliances" for the office in the Secretariat. The O.M. of
3 August 2017 (`doe-3d533de5a7`) refers to the 2009 O.M. and says "it has been decided to revise the existing
ceiling as follows": Rs 3.5 lakh and Rs 1.75 lakh at the residence, Rs 11.30 lakh and Rs 2.60 lakh in the
Secretariat. It does not say that the 2009 ceilings no longer apply.

R5 pairs the four ceilings by item (furniture and furnishings, electrical appliances) and by office (residence,
Secretariat), derives four `revisesValue` links, and finds that both 2017 provisions `implicitlyReplaces` their
2009 counterparts. The pairing rests on two readings made when encoding the case: the 2017 O.M.'s "office in
his bungalow" is the 2009 "office in his residence", and its "electrical appliances" for the Secretariat are
the 2009 "electrical and A/C appliances". R5 only compares what the encoding records.

### 4. Special (Duty) Allowance in the North-Eastern Region (Department of Expenditure, 1983 and 1988)

The O.M. of 14 December 1983 (`doe-c97f07ac1e`) granted a Special (Duty) Allowance "at the rate of 25 percent of
basic pay subject to a ceiling of Rs. 400/- per month". The O.M. of 1 December 1988 (`doe-e5ef2d8f57`) refers to
the 1983 O.M. and, for some matters, says so explicitly: "The existing provisions as contained in this
Ministry's O.M. dated 14.12.83 will continue". For the allowance it only gives a new rate, "at the rate of 12½%
of basic pay subject to a ceiling of Rs 1000/- per month", without saying that it replaces the 1983 rate.

R5 links the new percentage to the old one and the new ceiling to the old ceiling (two `revisesValue` links;
the percentages match because both are of basic pay) and finds that the 1988 provision `implicitlyReplaces` the
1983 one. The provisions that the 1988 O.M. keeps are not affected. The 1988 O.M. also refers to an O.M. of
30 March 1984, which is not in the corpus.

## Running the checks

To run all checks (OWL 2 DL profile, HermiT consistency, logic and rule tests, SHACL, competency questions, and
the quotes and checksums against the source documents), unzip the corpus archive in this folder, so that
`corpus/` sits next to `iado/`, and run:

```
conda env create -f iado/environment.yml
conda run -n iado python iado/scripts/check_iado.py --date 2026-12-18
```

Without `corpus/` the check skips the quotes and checksums and says so in its report.

Licences: CC BY 4.0 for the ontology, documentation, examples and data (`LICENSE`); MIT for the code
(`LICENSE-CODE`). The external vocabularies in `iado/ontology/external/` keep their own licences (see the
`SOURCES.md` there).

## Citation

If you use IADO, please cite it as:

Prantika Chakraborty and Debarshi Kumar Sanyal. IADO: Indian Administrative Documents Ontology, version 1.0.0.
Zenodo, 2026. https://doi.org/10.5281/zenodo.25370872

```bibtex
@software{chakraborty2026iado,
  author    = {Chakraborty, Prantika and Sanyal, Debarshi Kumar},
  title     = {{IADO}: Indian Administrative Documents Ontology},
  version   = {1.0.0},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25370872},
  url       = {https://doi.org/10.5281/zenodo.25370872}
}
```
