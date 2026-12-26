# Failed / unverified leads (round 89 scouting log)

Fetched 2026-12-26. All checks logged under tmp/round89/ (search_*.html, src_*.xml, abs_*.html).

## 1. Topacogullari, "The additive divisor problem in short intervals" — FAILED (does not exist)

- arXiv author search (https://arxiv.org/search/?searchtype=author&query=Topacogullari): exactly 5 papers:
  1. The fourth moment of individual Dirichlet L-functions on the critical line
  2. Combinatorial identities and Titchmarsh's divisor problem for multiplicative functions (with S. Drappeau, 1807.09569)
  3. The shifted convolution of generalized divisor functions (1605.02364)
  4. On a certain additive divisor problem (1512.05770)
  5. The Shifted Convolution of Divisor Functions (1506.02608)
- None is a short-intervals ADP paper. arXiv all-field search `all:"additive divisor" "short intervals"`: "Showing 1–1 of 1 results" — the only hit is Rudnick's ICM survey (arXiv:1501.01769), which mentions the topics but proves nothing here.
- Checked anyway: 1506.02608 abstract = d_3·d shifted convolution, global, uniform in shift; 1512.05770 abstract = "variant ... with linear factors", global. Neither covers Σ_{x<n≤x+H} d(n)d(n+h) on short intervals.

## 2. Sahay, dispersion-method / twin-prime paper — FAILED (not found)

- arXiv author search for "Sahay" (39 hits fetched, search_sahay.html): no number-theory paper on the dispersion method or twin primes located; grep of titles for divisor/dispersion/twin/correlation/shift returned nothing.
- Web search likewise returned no such paper (suggested Drappeau 1504.05549 instead).
- Probe of the guessed ID arXiv:2304.00680: it is a quantum-optics paper ("ultrastrong coupling between the elementary excitations of matter and microcavity modes"). Lead ID wrong.

## 3. Pointwise short-interval binary ADP in the literature — NEGATIVE RESULT (scouting)

- arXiv all-field search `all:"additive divisor problem"`: 11 hits total, none a pointwise short-interval theorem.
- PSW 2503.02962 (the most recent entry point): its own quantifiers are almost-all-x AND almost-all-h; its introduction surveys the state of the art and cites only DI (global, O(X^{2/3+o(1)})), MRT-I/II (averaged over h), Wang 2402.18342 (averaged over x, single function), and its own averaged theorem. No pointwise-in-x short-interval correlation asymptotic is cited anywhere.
- MRT-II 1712.08840: "short ranges" = short **shift** ranges; the n-sum is global.
- Balkanova–Frolenkov 1612.01143: error-term note for the **global** binary problem (Motohashi/Meurman methods).
- Conclusion recorded in proof.md: the pointwise middle-range proposition attempted in round 88 (P228) is not reachable by import from the current public literature; the honest importable statement is the averaged P237.

## 4. arXiv API rate-limiting — operational note

- export.arxiv.org/api/query returned "Rate exceeded." for all API queries after the initial burst (5 parallel WebFetch calls + 2 curl calls); abs pages and arxiv.org/html, ar5iv.labs.arxiv.org, and the arXiv search UI kept working. All scouting was completed through those endpoints. Raw outputs kept on disk (src_topacogullari.xml contains only "Rate exceeded."; the search-UI pages supersede it).
