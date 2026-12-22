# Initial source audit — 100X prototype

Date: 2026-12-22  
Scope: static inspection of the supplied `app.py` only. No live-case data used.

## Checks performed

- Python AST parse: PASS
- `python -m py_compile`: PASS
- Runtime dependency availability in the inspection environment: Streamlit, DuckDB and H3 were not installed; full application execution was therefore NOT VERIFIED.

## Findings

### Critical before evidentiary use

1. **Digest scope inconsistency.** `build_dossier()` embeds SHA-256 over the report body, while the UI separately calculates SHA-256 over the complete dossier including the embedded digest. The two values are expected to differ and their scopes are not labelled consistently. Introduce a canonical manifest with explicit byte ranges, encoding, algorithm and detached digest; verify it independently.
2. **No source provenance / chain-of-custody model.** Operational tables contain analytical fields but no immutable source-file hash, acquisition metadata, parser/version, record offsets, transformation history, operator, or custody events.
3. **No durable case isolation.** `get_db()` creates an in-memory database and seeds synthetic data. No persistent case store, access control or audit log exists.
4. **OCR status is not ingestion.** `process_ocr()` returns `AUTO_INGEST` for a heuristic score >= 0.90, but does not insert the normalized record into an operational table. The score is not a calibrated OCR correctness probability.

### High-priority analytical correctness

5. **IPDR heuristic limitations.** `detect_shared_socket()` uses a fixed 50 ms comparison, groups on destination IP/port, and uses packet sizes as an audio-like indicator. It does not model bidirectional flow identity, NAT, protocol/session semantics, capture loss, clock skew or carrier-specific fields. It cannot establish a voice call.
6. **Potential same-target self-matching.** If both target inputs normalize to the same MSISDN, the target list contains duplicates and the two sides of the comparison can refer to the same target.
7. **Graph edge loss.** A simple `networkx.Graph` stores one edge per node pair. Repeated calls/transactions can overwrite edge attributes rather than preserving event counts and individual records. Use an event/relationship table or MultiGraph and retain source-event references.
8. **Spatial interpretation.** H3 distance <= 1 combines records from different source types and treats them as proximity candidates. Cell-site and toll coordinates have different semantics and uncertainty; the report must retain source type, location accuracy/coverage and uncertainty and avoid claims of physical co-presence.
9. **Scaling.** Spatial matching iterates over A x B records in Python; shared-socket matching scans the opposite target's timestamps for each packet. Both can become expensive on large datasets.

### Operational and security gaps

10. **Runtime extension installation.** `INSTALL spatial; LOAD spatial;` occurs when the app initializes. This makes startup dependent on extension availability and potentially network access; extension version and integrity are not controlled.
11. **Error handling.** `qdf()` catches query errors, displays them in the UI and returns an empty DataFrame. Downstream logic may then treat an execution failure as absence of evidence. Errors must remain explicit and fail closed.
12. **Input validation and privacy.** MSISDN normalization strips non-digits but does not validate country/numbering context or preserve raw input. No role-based access, redaction, encryption or secrets-management design exists.
13. **Synthetic-data boundary.** The current UI and data model are demonstrator-oriented. A production ingestion path must prevent synthetic fixtures from being mistaken for case evidence.

## Recommended next engineering sequence

1. Freeze and hash the supplied prototype as an immutable baseline.
2. Establish a real repository and a protected baseline/feature-branch workflow.
3. Establish a clean Python 3.11 environment, lock dependencies and run the app plus deterministic tests.
4. Split UI, domain models, ingestion, analytics, persistence and reporting into modules.
5. Implement evidence manifests, source-event lineage and independent digest verification before adding more analytics.
6. Correct graph and IPDR models; add known-answer fixtures and independent examiner review.
7. Add case isolation, RBAC, audit, encrypted storage, backup/restore and threat modelling.
8. Benchmark and validate on representative, lawfully obtained datasets before release claims.

This is an initial source review, not a complete security audit, forensic validation, or legal admissibility opinion.
