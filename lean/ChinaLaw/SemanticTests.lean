import ChinaLaw.SemanticData

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.SemanticTests
open ChinaLaw ChinaLaw.Semantic

def validSpan : SourceSpan :=
  { document := "d1", article := 1, suffix := "", paragraph := 0, item := "",
    start := 0, stop := 10, quoteHash := "h", region := "main" }

def validTemplate : NormTemplate :=
  { id := "t1", docId := "d1", modality := .duty, actorRole := "行政机关",
    actionKey := "履行职责", actionHash := "a", consequenceHash := "",
    stage := "general", priority := "" }

def validApplicability : Applicability :=
  { actorRole := "行政机关", stage := "general", conditions := [], exceptions := [],
    timeScope := "", priority := "" }

def validNorm : NormInstance :=
  { id := "n1", ordinal := 1, template := validTemplate, span := validSpan,
    applicability := validApplicability, quoteHash := "h", inheritedFrom := [] }

theorem valid_norm_is_accepted : NormInstance.valid validNorm = true := by
  decide +kernel

def badSpan : NormInstance := { validNorm with span := { validSpan with stop := 0 } }

theorem empty_span_is_rejected : NormInstance.valid badSpan = false := by
  decide +kernel

def badActor : NormInstance :=
  { validNorm with applicability := { validApplicability with actorRole := "当事人" } }

theorem actor_mismatch_is_rejected : NormInstance.valid badActor = false := by
  decide +kernel

def validDefinition : Definition :=
  { term := "甲", scope := "d1#1", textHash := "t", span := validSpan, dependencies := [] }

theorem valid_definition_is_accepted : Definition.valid validDefinition = true := by
  decide +kernel

def badDependency : Definition :=
  { validDefinition with dependencies := [{ target := "", kind := .reference, targetScopes := ["s"] }] }

theorem empty_dependency_target_is_rejected : Definition.valid badDependency = false := by
  decide +kernel

theorem corpus_audit_summary_is_valid : AuditSummary.valid SemanticData.auditSummary = true := by
  decide +kernel

theorem corpus_negative_regression_is_complete :
    SemanticData.auditSummary.negativeTotal = 40 ∧
    SemanticData.auditSummary.negativePassed = 40 ∧
    SemanticData.auditSummary.negativeFailed = [] := by
  decide +kernel

end ChinaLaw.SemanticTests
