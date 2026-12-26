# Round 19 lead ledger summary

## Accepted outcome

The independent verifier rebuilt the Gram matrices from the partition basis and
ACCEPTed all four exact rational certificates in tmp/round19/tool/. Certified
strict finite-dimensional lower bounds:

- M_4(c_9)  ~= 1.845407546931627672... > 9227/5000 = 1.84540
- M_4(c_10) ~= 1.845407824184112242... > 9227/5000 = 1.84540
- M_5(c_11) ~= 2.007144898217582380... > 100357/50000 = 2.00714
- M_6(c_10) ~= 2.143738886874999309... > 21437/10000 = 2.1437

The increments over Round 18 are exact and positive, roughly 1e-6 to 1e-7.
The exact Gram identities, basis order, denominator LCMs, factor k, coprimality
and cleared-denominator inequalities were independently checked. The high J
nullities 18,27,29,12 are real QQ nullities; the certificate uses quadratic
forms, not inversion of J.

## Scope

These remain finite-dimensional lower bounds for a fixed symmetric subspace,
not global M_k. They are far below M_k>4. No new H1, prime-gap or twin-prime
consequence follows. Compared with Polymath8b Table 3 only the printed
five-decimal values 1.84540/2.00714 are exceeded; no claim about the authors'
unprinted internal precision or a world record.

## Next

Further degree increases show diminishing positive increments; do not continue
without a new reason or a new basis family. A future step needs either a real
threshold crossing (M_k>4) or a structurally different Maynard weight/tuple
space.
