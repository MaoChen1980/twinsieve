# Round 24 verifier audit — admissible k=49 tuple of diameter 240

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Files audited (SHA256):**

```
640FC2EF26CE0030582E309622C4EB91D36FDEF762F0399B25AC203F3D1EB2EE  tmp/round24/tuple/tuple_checks.json
86D3244A3340A4056EC2DB2C217EACB8BB38453B5D5B2A78F8758B15EBA154C2  tmp/round24/tuple/report.md
587A859DCC5AE46F245C6FFE7F7E1543B79BE0D94C7567DEAAD40735C3E9E91A  tmp/round24/tuple/verify_tuples.py
```

Wrote only under `tmp/round24/verifier/`.

## Verdict

**ACCEPT** for the combinatorial claim: the 49 offsets stored as
`zhang_49_240` in `tuple_checks.json` form a normalized admissible 49-tuple of
diameter **240 < 246**.

This is an admissibility-only result. **It is not an H1 improvement and does
not alone imply one.** The report explicitly says that an admissible tuple is
only the combinatorial half and that the `M_k`/distribution input is outside
this task; I found no claim of a new H1 bound in the report. To deduce
`H1 <= 240` via Maynard's Prop. 4.2 one would still need the corresponding
`k=49` analytic input (e.g. the strict threshold `M_49 > 4` at a suitable level
of distribution, or a stronger explicit input); none is established here.

---

## 1. Independent computation (no import of `verify_tuples.py`)

Script: `tmp/round24/verifier/verify_tuple_independent.py`. It reads the JSON
and recomputes everything from the offsets:

* For `zhang_49_240`: `len(offsets)=49`, sorted strictly increasing, all
  distinct, normalized `min=0`, `max=240`, diameter `max-min=240`, all even.
* Generated all primes `p<=49` by trial division:
  `[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]`, exactly the stored
  `primes_checked`.
* For each such `p`, computed the complete occupied residue set
  `{h mod p}` and the complete missing set. Recomputed `nu_p`,
  `missing_count`, the first (smallest) missing residue, and the pass flag.
  **Every field of every `prime_profile` entry matches the JSON exactly.**
  Every `nu_p < p`.
* Recomputed profiles for the other two tuples in `tuple_checks.json` too
  (`polymath_50_246`, `polymath_50_delete_first_49_242`); all match.
* Additionally verified the two greedy tuples in `search_probe_results.json`
  (`greedy_narrow_49`, `greedy_narrow_50`) are admissible.
* The report's displayed 49- and 50-offset lists match the JSON offsets
  element-for-element (parsed from the markdown code blocks).
* The report's profile table (both `nu_p` columns and both first-missing
  columns, 15 rows) matches the independently recomputed JSON profile.

### Recomputed profile for `zhang_49_240` (all primes p<=49)

| p | nu_p | missing_count | first missing | all missing residues |
|---:|---:|---:|---:|---|
| 2 | 1 | 1 | 1 | `[1]` |
| 3 | 2 | 1 | 1 | `[1]` |
| 5 | 4 | 1 | 4 | `[4]` |
| 7 | 6 | 1 | 3 | `[3]` |
| 11 | 10 | 1 | 7 | `[7]` |
| 13 | 12 | 1 | 5 | `[5]` |
| 17 | 16 | 1 | 11 | `[11]` |
| 19 | 18 | 1 | 14 | `[14]` |
| 23 | 22 | 1 | 16 | `[16]` |
| 29 | 28 | 1 | 18 | `[18]` |
| 31 | 29 | 2 | 4 | `[4,18]` |
| 37 | 34 | 3 | 7 | `[7,16,17]` |
| 41 | 37 | 4 | 11 | `[11,14,21,40]` |
| 43 | 36 | 7 | 1 | `[1,18,19,22,28,31,37]` |
| 47 | 37 | 10 | 7 | `[7,10,14,18,19,23,28,33,37,43]` |

All `nu_p` entries are strictly less than `p`; the largest occupancy is 37 at
p=47 and 37 at p=41, both still below p. The report table entries match this
recomputation.

### Large primes p>49

The stated reason is correct: a set of 49 offsets occupies at most 49 residue
classes modulo any p. For every prime `p>49` one has `p>=53>49`, so at least
one of the p classes is untouched. Hence no prime larger than k can obstruct
admissibility, and checking all primes p≤k is sufficient. (For a prime p=k
one would need to check it explicitly; k=49 is not prime and p≤49 already has
been exhaustively checked. The general argument is only used for p>k, as
stated.)

---

## 2. The reference 50-tuple and other displayed tuples

* `polymath_50_246`: 50 distinct sorted even offsets, min 0, max/diameter 246.
  All primes p≤50 recomputed; all `nu_p<p`. Its profile matches the report
  table (e.g. p=29: ν=27, missing 9; p=41: ν=36, missing 1; p=47: ν=39,
  missing 18).
* `polymath_50_delete_first_49_242`: 49 offsets, diameter 242, admissible.
* `greedy_narrow_49` (diameter 242) and `greedy_narrow_50` (diameter 246)
  from `search_probe_results.json`: independently checked admissible.

Thus the "strictly below 246" statement is true for the k=49 tuple (240<246;
the separate locally derived k=49 tuple has diameter 242<246 as well). This
comparison is purely about tuple diameters; it is not a bound on prime gaps.

---

## 3. H1 / distribution-threshold caveat

The report states (lines 17-20): "This report makes no new H1 claim. An
admissible tuple alone is only the combinatorial half of a bounded-gap
theorem; one also needs the corresponding M_k/distribution input, which is
outside this task." That is the correct scope. In particular:

* Existence of a diameter-240 admissible 49-tuple does **not** by itself yield
  `H1 <= 240`.
* It would additionally require e.g. a strict `M_49 > 4` at level
  `theta < 1/2` (or an equivalently strong distribution input) and the
  applicable Maynard/Polymath8b implication. No such `M_49` threshold or
  distribution result is established or claimed in this Round-24 tuple
  directory.
* Consequently no new H1/world-record claim is justified, and the report
  makes none. The OEIS minimality statement (`H(49)=240`, `H(50)=246`) is
  attributed but not independently proved by these finite checks; the report
  itself correctly says the lower-bound optimality is not independently
  proved here.

I did not independently retrieve the Zenodo provenance page or audit the
attribution; the ACCEPT above concerns the explicit integer offsets in the
JSON and their admissibility arithmetic, which is all that is needed for the
claimed combinatorial statement.

---

## 4. Reproduce

```powershell
python tmp/round24/verifier/verify_tuple_independent.py
python tmp/round24/verifier/check_report_table.py
python tmp/round24/verifier/check_report_tuples.py
```

Output: `verify_tuple_independent_output.txt`,
`check_report_table.py` result (15 table rows match),
`check_report_tuples.py` result (displayed lists match JSON).
