/-!
# Normative rules and audit faults

This module is the proof boundary for corpus-wide normative audits.  A `Norm`
binds a heuristic or reviewed legal rule to an article key and an exact quote
hash.  A `Fault` records an audit candidate.  The generated theorems prove data
integrity and key-space properties; they do not certify legal interpretation.
-/

namespace ChinaLaw.Norms

inductive Kind where
  | duty | prohibition | permission | power | right | definition
  | penalty | effect | procedure | liability | purpose | other
  deriving Repr, DecidableEq

structure Norm where
  id : String
  ordinal : Nat
  docId : String
  article : Nat
  suffix : String
  kind : Kind
  actor : String
  action : String
  conditions : List String
  exceptions : List String
  consequence : String
  refs : List Nat
  quoteHash : String
  amounts : List String
  periods : List String
  openConcepts : List String
  deriving Repr, DecidableEq

namespace Norm

def key (n : Norm) : String := n.docId ++ "#" ++ toString n.article ++ n.suffix ++ "#" ++ n.id

def valid (n : Norm) : Bool :=
  n.id != "" && n.ordinal > 0 && n.docId != "" && n.article > 0 && n.quoteHash != "" &&
  n.refs.all (fun r => r > 0)

def keyValid (n : Norm) : Bool :=
  n.ordinal > 0 && n.article > 0 && n.refs.all (fun r => r > 0)

def refsInRange (n : Norm) (articleCount : Nat) : Bool :=
  n.refs.all (fun r => r > 0 && r <= articleCount)

end Norm

inductive Family where
  | reference | numbering | wording | logic | outdated | metadata
  deriving Repr, DecidableEq

structure Fault where
  id : String
  family : Family
  rule : String
  severity : String
  docId : String
  article : Nat
  detail : String
  evidence : String
  deriving Repr, DecidableEq

namespace Fault

def valid (f : Fault) : Bool :=
  f.id != "" && f.rule != "" && f.severity != "" && f.docId != "" && f.detail != ""

def isReview (f : Fault) : Bool := f.severity == "review"
def isError (f : Fault) : Bool := f.severity == "error"

end Fault

end ChinaLaw.Norms
