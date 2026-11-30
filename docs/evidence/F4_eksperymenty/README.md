# Research scripts (evidence, kept as run)

These folders hold the one-off scripts behind the experiments in `docs/evidence` (vegetation, water balance,
soil moisture, data assimilation and their checks). They are kept **exactly as they were run**, so every number
in the evidence notes can be traced to the code that produced it. That is why they are not refactored: some chain
each other with `exec(...)`, use short names and several statements per line.

They are not part of the product. The reusable, tested code is the `agriscreen/` package: it is linted with
`ruff` and covered by the offline self-test in CI (`python -m agriscreen selftest`).

_PL: skrypty badawcze zachowane w wersji, w której je uruchomiono (dowód do notatek w `docs/evidence`); kod
produktu jest w pakiecie `agriscreen/`._
