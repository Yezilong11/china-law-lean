import ChinaLaw.Semantic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.SemanticData.ExternalAuditFf8080816f3cbb3c016f40edf1310bdd
open ChinaLaw ChinaLaw.Semantic

def norms : List NormInstance := [
]

def definitions : List Definition := [
]

def findings : List Semantic.Finding := [
]

theorem norm_ordinals_contiguous : contiguousFromOne (norms.map NormInstance.ordinal) = true := by decide +kernel
theorem norm_spans_ordered : norms.all (fun n => n.span.start < n.span.stop) = true := by decide +kernel
theorem definitions_valid : definitions.all Definition.valid = true := by decide +kernel
theorem findings_all_review : findings.all Semantic.Finding.isReview = true := by decide +kernel
theorem norm_count : norms.length = 0 := by decide +kernel
theorem definition_count : definitions.length = 0 := by decide +kernel
theorem finding_count : findings.length = 0 := by decide +kernel

end ChinaLaw.SemanticData.ExternalAuditFf8080816f3cbb3c016f40edf1310bdd
