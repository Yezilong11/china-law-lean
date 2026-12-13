import ChinaLaw.Basic

/-!
# Semantic v2 proof boundary

This module mirrors the span-aware semantic inventory used by the Python
auditor.  It proves source-span ordering, normative-instance integrity,
definition dependency validity and audit-summary consistency.  It does not
prove that a heuristic legal reading is substantively correct.
-/

namespace ChinaLaw.Semantic

inductive Modality where
  | duty | prohibition | permission | power | right | definition
  | procedure | effect | penalty | liability | purpose | other
  deriving Repr, DecidableEq

inductive Polarity where
  | positive | negative | exception
  deriving Repr, DecidableEq

structure SourceSpan where
  document : String
  article : Nat
  suffix : String
  paragraph : Nat
  item : String
  start : Nat
  stop : Nat
  quoteHash : String
  region : String
  deriving Repr, DecidableEq

namespace SourceSpan

def valid (s : SourceSpan) : Bool :=
  s.document != "" && s.article > 0 && s.start < s.stop && s.quoteHash != "" && s.region != ""

def key (s : SourceSpan) : String :=
  s.document ++ "#" ++ toString s.article ++ s.suffix ++
  "/p" ++ toString s.paragraph ++ "/" ++ (if s.item == "" then "root" else s.item) ++
  ":" ++ toString s.start ++ "-" ++ toString s.stop

end SourceSpan

structure Condition where
  text : String
  polarity : Polarity
  scope : String
  deriving Repr, DecidableEq

namespace Condition

def valid (c : Condition) : Bool :=
  c.text != "" && c.scope != ""

end Condition

structure Applicability where
  actorRole : String
  stage : String
  conditions : List Condition
  exceptions : List Condition
  timeScope : String
  priority : String
  deriving Repr, DecidableEq

namespace Applicability

def valid (a : Applicability) : Bool :=
  a.actorRole != "" && a.stage != "" &&
  a.conditions.all Condition.valid && a.exceptions.all Condition.valid

def signature (a : Applicability) : String :=
  a.actorRole ++ "::" ++ a.stage ++ "::" ++ toString a.conditions.length ++ "::" ++
  toString a.exceptions.length ++ "::" ++ a.timeScope

end Applicability

structure NormTemplate where
  id : String
  docId : String
  modality : Modality
  actorRole : String
  actionKey : String
  actionHash : String
  consequenceHash : String
  stage : String
  priority : String
  deriving Repr, DecidableEq

namespace NormTemplate

def valid (t : NormTemplate) : Bool :=
  t.id != "" && t.docId != "" && t.actorRole != "" && t.actionKey != "" &&
  t.actionHash != "" && t.stage != ""

end NormTemplate

structure NormInstance where
  id : String
  ordinal : Nat
  template : NormTemplate
  span : SourceSpan
  applicability : Applicability
  quoteHash : String
  inheritedFrom : List String
  deriving Repr, DecidableEq

namespace NormInstance

def valid (n : NormInstance) : Bool :=
  n.id != "" && n.ordinal > 0 && n.template.valid && n.span.valid && n.applicability.valid &&
  n.template.docId == n.span.document &&
  n.template.actorRole == n.applicability.actorRole &&
  n.template.stage == n.applicability.stage &&
  n.quoteHash == n.span.quoteHash

end NormInstance

inductive DependencyKind where
  | reference | definition
  deriving Repr, DecidableEq

structure Dependency where
  target : String
  kind : DependencyKind
  targetScopes : List String
  deriving Repr, DecidableEq

namespace Dependency

def valid (d : Dependency) : Bool :=
  d.target != "" && d.targetScopes.all (fun scope => scope != "")

end Dependency

structure Definition where
  term : String
  scope : String
  textHash : String
  span : SourceSpan
  dependencies : List Dependency
  deriving Repr, DecidableEq

namespace Definition

def valid (d : Definition) : Bool :=
  d.term != "" && d.scope != "" && d.textHash != "" && d.span.valid &&
  d.dependencies.all Dependency.valid

end Definition

structure Finding where
  id : String
  category : String
  rule : String
  severity : String
  docId : String
  article : Nat
  messageHash : String
  deriving Repr, DecidableEq

namespace Finding

def valid (f : Finding) : Bool :=
  f.id != "" && f.category != "" && f.rule != "" && f.severity != "" &&
  f.docId != "" && f.messageHash != ""

def isReview (f : Finding) : Bool := f.severity == "review"

end Finding

structure AuditSummary where
  documents : Nat
  articles : Nat
  norms : Nat
  definitions : Nat
  dataErrors : Nat
  reviewCount : Nat
  externalCount : Nat
  negativeTotal : Nat
  negativePassed : Nat
  negativeFailed : List String
  legoConceptCards : Nat
  legoGraphEdges : Nat
  legoGoldArticles : Nat
  legoLinkedArticles : Nat
  legoTextMatches : Nat
  deriving Repr, DecidableEq

namespace AuditSummary

def valid (s : AuditSummary) : Bool :=
  s.documents > 0 && s.articles > 0 && s.norms > 0 &&
  s.dataErrors == 0 && s.negativeTotal == 40 && s.negativePassed == 40 &&
  s.negativeFailed == [] && s.legoTextMatches == s.legoGoldArticles

end AuditSummary

end ChinaLaw.Semantic
