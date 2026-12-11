import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f40d5cf830663
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f40d5cf830663", family := "external-regulation-ff8080816f3cbb3c016f40d5cf830663", version := "2026-12-10", published := 19820227, effective := none, articleCount := 0, sourceHash := "cd0f2e1c625043893e39f4ece2d9ea21fc9952169876912a18f2e716dceb55fe", subarticles := [] }

def articles : List Article := [
]

def references : List Reference := [
]

def numbers : List Nat := []
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 0 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f40d5cf830663
