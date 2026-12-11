/-!
# China Law Lean: proof boundary

The generated data proves mechanical properties of the committed corpus:
document identifiers are unique, article keys are unique, article numbering is
contiguous where the source says it is, dates are ordered, and every reference
included in the resolved set points to an article that exists.

The proofs do **not** establish that a statute was interpreted correctly, that a
court would apply it a certain way, or that the official source is complete.
Those questions require legal review and are deliberately outside this kernel.
-/

namespace ChinaLaw

/-- A dated version of a law.  Dates are encoded as `YYYYMMDD` natural numbers. -/
structure Document where
  id : String
  family : String
  version : String
  published : Nat
  effective : Option Nat
  articleCount : Nat
  /-- SHA-256 of the official source file, binding this data to its provenance. -/
  sourceHash : String
  /-- Explicit `之一`-style article keys, represented as `(baseNumber, suffix)`. -/
  subarticles : List (Nat × String)
  deriving Repr, DecidableEq

/-- An article is represented by its stable document key, number and text hash. -/
structure Article where
  docId : String
  number : Nat
  suffix : String
  textHash : String
  deriving Repr, DecidableEq

/-- An explicit reference extracted from the text. -/
structure Reference where
  sourceDoc : String
  sourceArticle : Nat
  sourceSuffix : String
  targetDoc : String
  targetArticle : Nat
  targetSuffix : String
  kind : String
  resolved : Bool
  deriving Repr, DecidableEq

namespace Document

/-- Basic metadata invariant: a version cannot take effect before publication. -/
def valid (d : Document) : Bool :=
  d.effective.all (fun effective => d.published ≤ effective) && d.id != "" && d.sourceHash != "" &&
  d.subarticles.all (fun k => k.1 > 0 && k.1 ≤ d.articleCount && k.2 != "")

end Document

namespace Article

/-- Stable key used for duplicate detection. -/
def key (a : Article) : String := a.docId ++ "#" ++ toString a.number ++ a.suffix

/-- Article numbers are positive and carry a non-empty source hash. -/
def valid (a : Article) : Bool :=
  a.number > 0 && a.docId != "" && a.textHash != ""

end Article

namespace Reference

/-- A resolved reference must point to a source and target article in the corpus. -/
def ok (r : Reference) (docs : List Document) (articles : List Article) : Bool :=
  docs.any (fun d => d.id == r.sourceDoc) &&
  articles.any (fun a => a.docId == r.sourceDoc && a.number == r.sourceArticle && a.suffix == r.sourceSuffix) &&
  (if r.resolved then
      docs.any (fun d => d.id == r.targetDoc) &&
      articles.any (fun a => a.docId == r.targetDoc && a.number == r.targetArticle && a.suffix == r.targetSuffix)
    else true)

/-- Scalable key-space check.

Base article existence follows from `contiguousFromOne numbers`; explicit
subarticle existence follows from `subarticles`, which the generated module
proves equal to the non-empty suffixes in `articles`.  This avoids an O(r × a)
kernel search for every reference.
-/
def keyOk (r : Reference) (docs : List Document) : Bool :=
  match docs.find? (fun d => d.id == r.sourceDoc) with
  | none => false
  | some src =>
    r.sourceArticle > 0 && r.sourceArticle ≤ src.articleCount &&
    (r.sourceSuffix == "" || src.subarticles.contains (r.sourceArticle, r.sourceSuffix)) &&
    (if r.resolved then
      match docs.find? (fun d => d.id == r.targetDoc) with
      | none => false
      | some dst =>
        r.targetArticle > 0 && r.targetArticle ≤ dst.articleCount &&
        (r.targetSuffix == "" || dst.subarticles.contains (r.targetArticle, r.targetSuffix))
      else true)

/-- The target key is outside the target document's declared key space. -/
def targetKeyMissing (r : Reference) (docs : List Document) : Bool :=
  match docs.find? (fun d => d.id == r.targetDoc) with
  | none => true
  | some dst =>
    !(r.targetArticle > 0 && r.targetArticle ≤ dst.articleCount &&
      (r.targetSuffix == "" || dst.subarticles.contains (r.targetArticle, r.targetSuffix)))

/-- The target article is absent from the committed corpus. -/
def targetMissing (r : Reference) (docs : List Document) (articles : List Article) : Bool :=
  !(docs.any (fun d => d.id == r.targetDoc) &&
      articles.any (fun a => a.docId == r.targetDoc && a.number == r.targetArticle && a.suffix == r.targetSuffix))

end Reference

/-- A sorted list of article numbers is contiguous from one when it equals `1..n`. -/
def contiguousFromOne (numbers : List Nat) : Bool :=
  numbers == (List.range (numbers.length + 1)).drop 1

/-- A positive number no larger than a contiguous list's length is in it. -/
theorem mem_of_contiguousFromOne {numbers : List Nat}
    (h : contiguousFromOne numbers = true) {n : Nat}
    (hpos : 0 < n) (hle : n ≤ numbers.length) : n ∈ numbers := by
  have hnumbers : numbers = (List.range (numbers.length + 1)).drop 1 := by
    simpa [contiguousFromOne] using h
  rw [hnumbers, List.mem_iff_getElem]
  have hi : n - 1 < (List.drop 1 (List.range (numbers.length + 1))).length := by
    simp only [List.length_drop, List.length_range]
    omega
  refine ⟨n - 1, hi, ?_⟩
  rw [List.getElem_drop, List.getElem_range]
  omega

/-- A small, kernel-checkable finding type used by mutation tests. -/
structure Finding where
  rule : String
  docId : String
  article : Nat
  detail : String
  deriving Repr, DecidableEq

end ChinaLaw
