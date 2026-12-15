/-!
# Minimal proof contract for legal formalization

The formal line has one authority: Lean definitions and kernel-checked theorems.
This module only records provenance.  It does not extract legal meaning and it
does not claim that a theorem's translation is legally correct.

A `Formalization` links a theorem name to source provisions and to the
assumptions under which the theorem is stated.  Python may check this index, but
the theorem and its proof remain the formal artifact.
-/

namespace ChinaLawFormal

/-- A precise source provision.  `textHash` binds the reference to the committed
normalized article text. -/
structure ProvisionRef where
  document : String
  article : Nat
  paragraph : Nat := 0
  item : String := ""
  textHash : String
  deriving Repr, DecidableEq

/-- Review status is provenance, not a kernel proposition. -/
inductive ReviewStatus where
  | prototype
  | translated
  | legallyReviewed
  deriving Repr, DecidableEq

/-- A theorem-level provenance record. -/
structure Formalization where
  theoremName : String
  sources : List ProvisionRef
  assumptions : List String
  status : ReviewStatus
  deriving Repr, DecidableEq

namespace ProvisionRef

def valid (p : ProvisionRef) : Bool :=
  p.document != "" && p.article > 0 && p.textHash != ""

def key (p : ProvisionRef) : String :=
  p.document ++ "#" ++ toString p.article ++ "/p" ++ toString p.paragraph ++
    "/" ++ (if p.item == "" then "root" else p.item)

end ProvisionRef

namespace Formalization

def valid (f : Formalization) : Bool :=
  f.theoremName != "" && !f.sources.isEmpty && f.sources.all ProvisionRef.valid

end Formalization

end ChinaLawFormal
