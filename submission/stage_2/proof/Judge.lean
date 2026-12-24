import Mathlib.Data.Nat.Prime.Basic
import TwinPrime

example : ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := twin_prime_conjecture
