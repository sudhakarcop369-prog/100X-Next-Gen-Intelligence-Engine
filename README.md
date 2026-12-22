# 100X Next-Gen Intelligence Engine

**Status: prototype / research demonstrator — not production or court-ready.**

100X is intended to support evidence-led, cross-domain investigative analysis across telecom (CDR/IPDR), financial, transport/FASTag, location and imported digital-forensic artefacts. It is designed to complement specialist acquisition and examination tools, not replace lawful acquisition, validated parsers, or examiner judgement.

## Current baseline

The initial source is a single-file Streamlit + DuckDB demonstrator (`app.py`). It generates synthetic data and demonstrates preliminary CDR/IPDR, H3, graph and OCR/HITL concepts. It does not yet provide production ingestion, durable case storage, access control, source-level provenance, validated analytics, or a hardened chain of custody.

## Safety and evidentiary limitations

- Synthetic data only; do not enter real case data into this prototype.
- IPDR packet-size/timing heuristics do not prove a voice call or identify its content.
- H3/cell/toll proximity is an investigative lead, not proof of physical presence.
- OCR confidence is a heuristic, not a calibrated probability of correctness.
- A SHA-256 digest alone does not establish acquisition provenance, lawful authority, authenticity, or admissibility.
- All analytical findings require independent validation by an authorized examiner.

## Development principles

1. Preserve original source records and immutable acquisition metadata.
2. Every transformation must be versioned, attributable and reproducible.
3. Separate observations, derived leads, hypotheses and conclusions.
4. Represent uncertainty, coverage limitations and alternative explanations.
5. Require human review for consequential decisions and report statements.
6. Reuse mature open-source components only after licence, security, maintenance and validation review.

## Prototype setup

Python 3.11 is the intended baseline. Install dependencies from `requirements.txt`, then run:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

The current prototype attempts to install DuckDB's spatial extension at runtime. This requires a compatible extension and may require network access; it is a known limitation, not a production deployment strategy.

## Roadmap gates

- [ ] Reproducible dependency lock and clean environment build
- [ ] Automated unit and integration tests with deterministic synthetic fixtures
- [ ] Fix digest scope and introduce a verifiable evidence manifest
- [ ] Correct event-level graph model and preserve repeated relationships
- [ ] Replace heuristic confidence labels with calibrated/validated measures
- [ ] Build ingestion adapters with source hashes, schemas and provenance
- [ ] Add case isolation, durable storage, RBAC and audit logging
- [ ] Independent validation against known-answer datasets
- [ ] Performance, security, backup/restore and deployment testing

No feature is considered complete solely because generated code compiles or a UI renders.
