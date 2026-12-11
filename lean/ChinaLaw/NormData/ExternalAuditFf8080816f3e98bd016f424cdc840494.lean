import ChinaLaw.Norms
import ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f424cdc840494

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.NormData.ExternalAuditFf8080816f3e98bd016f424cdc840494
open ChinaLaw ChinaLaw.Norms

def norms : List Norm := [
]

def faults : List Fault := [
]

def coveredArticles : List (Nat × String) := [
]

theorem norm_ordinals_contiguous : contiguousFromOne (norms.map Norm.ordinal) = true := by decide +kernel
theorem norms_key_valid : norms.all Norm.keyValid = true := by decide +kernel
theorem norm_refs_in_range : norms.all (fun n => n.refsInRange ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f424cdc840494.document.articleCount) = true := by decide +kernel
theorem covered_articles_count : coveredArticles.length = ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f424cdc840494.document.articleCount := by decide +kernel
theorem faults_valid : faults.all Fault.valid = true := by decide +kernel
theorem faults_all_review : faults.all Fault.isReview = true := by decide +kernel

end ChinaLaw.NormData.ExternalAuditFf8080816f3e98bd016f424cdc840494
