# Minimal legal formalization prototype

This directory is the new proof-carrying formalization line.  It intentionally
does not depend on the heuristic semantic inventory.

## Authority

The authority is the Lean source in this directory:

- `ChinaLawFormal/Source.lean` defines the minimal provenance contract;
- `ChinaLawFormal/SourceRegistry.lean` binds source articles to text hashes;
- `ChinaLawFormal/Studies/AdministrativePunishment.lean` contains ten explicit
  formal statements and kernel-checked proofs;
- `ChinaLawFormal/Studies/AdministrativePunishmentScenarios.lean` contains
  concrete synthetic model checks.

`formalizations.json` is only a queryable provenance index.  Python checks that
its theorem names and source hashes match the Lean artifacts; it does not
produce legal meaning.

## Proof contract

Every formalization must have:

1. an explicit Lean theorem;
2. a kernel-checked proof;
3. at least one source article;
4. a source text hash;
5. explicit modelling assumptions;
6. a review status.

Forbidden in the trusted proof line:

- `sorry`;
- `admit`;
- `native_decide`;
- additional `axiom` declarations.

## Boundary

The kernel proves the stated Lean proposition.  It does not prove that the
translation from natural-language law is legally correct.  That fidelity remains
an explicit legal-review question.

The older `lean/ChinaLaw/Semantic*`, `data/semantic/inventory_v2.json`, and the
round-two semantic review are retained as legal-NLP research artifacts and
review leads.  They are not part of this proof contract.

## Reproduce

```bash
python tools/generate_formal_source_registry.py
python tools/check_formal_prototype.py
lake build ChinaLawFormal
```
