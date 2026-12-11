import ChinaLaw.NormData

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.NormTests
open ChinaLaw ChinaLaw.Norms

def validNorm : Norm :=
  { id := "n1", ordinal := 1, docId := "d1", article := 1, suffix := "", kind := .duty,
    actor := "行政机关", action := "依法履行职责", conditions := [], exceptions := [],
    consequence := "", refs := [1], quoteHash := "abc", amounts := [], periods := [],
    openConcepts := [] }

theorem valid_norm_is_accepted : Norm.valid validNorm = true := by
  decide +kernel

def invalidNorm : Norm := { validNorm with ordinal := 0 }

theorem zero_ordinal_is_rejected : Norm.valid invalidNorm = false := by
  decide +kernel

def duplicateNorms : List Norm := [validNorm, validNorm]

theorem duplicate_norm_ordinals_are_rejected :
    (duplicateNorms.map Norm.ordinal).Nodup = false := by
  decide +kernel

def reviewFault : Fault :=
  { id := "f1", family := .logic, rule := "test", severity := "review",
    docId := "d1", article := 1, detail := "candidate", evidence := "" }

def errorFault : Fault := { reviewFault with severity := "error" }

theorem review_fault_is_accepted : Fault.isReview reviewFault = true := by
  decide +kernel

theorem error_fault_is_not_review : Fault.isReview errorFault = false := by
  decide +kernel

theorem corpus_has_no_error_faults : NormData.faults.all (fun f => !Fault.isError f) = true := by
  decide +kernel

end ChinaLaw.NormTests
