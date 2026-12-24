import Lake
open Lake DSL

package twinPrime where

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.37.1"

@[default_target]
lean_lib TwinPrime where
  globs := #[.one `TwinPrime, .one `Covering, .one `ProofPlan]
