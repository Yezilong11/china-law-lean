import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f412396fc1973
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f412396fc1973", family := "external-regulation-ff8080816f3cbb3c016f412396fc1973", version := "2026-12-10", published := 20110108, effective := none, articleCount := 13, sourceHash := "f8c18b93eb3e8333fff2eb87d653ab5ee83286fa88ee4fe989a82db9a08a5c4a", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 1, suffix := "", textHash := "bc520f2b40ca1f1959fb6647dfdaded0aed16c1502d29b16da9385cf54a0be6b" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 2, suffix := "", textHash := "9ca3d5be6f24e59982cc8c82259d8a8937a557de3f7ad178a2c41304ad10333a" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 3, suffix := "", textHash := "5546b6bc84340c372e14bf520abd34e0a7ce31639af70eea16c16af7c5dea8d1" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 4, suffix := "", textHash := "5629fc241b299333e085137127786795dca9426b7f8f8b10143562214d0577c6" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 5, suffix := "", textHash := "ef0a7b2ff5039b5e13392cc50b90f89eedd346bb6a5dc34f6a73aec738467c2b" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 6, suffix := "", textHash := "55cb2c5536f2d54872c62f4b11dc1454e299d717150025d3105a8337143105b9" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 7, suffix := "", textHash := "f92f63f64a7fdc4782b1bdb30ea95dec766043e404943eebeecd68816171a40e" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 8, suffix := "", textHash := "ce37d6b60be6216c61576db61957dbd96a6be34a4dabd4652ee3a5ecec8fb460" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 9, suffix := "", textHash := "d6a1d72c50c09e80dd58511ff1d3ad4aba3c6e00144b0d357dd52a4d98e151b5" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 10, suffix := "", textHash := "652bde9516d0ded1aa3a6f566ff82934e1d656fc3f5cf782adfc169f71f01bcc" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 11, suffix := "", textHash := "8cb11c35da97ffeb0f8247f48c361880925f6c2414bac2ba6782d85266e4d0bd" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 12, suffix := "", textHash := "fffc30b17364baf940cc16953ce9541936c0b1b4db0a3ff4d7b88f1efe901bb2" },
  { docId := "external-audit-ff8080816f3cbb3c016f412396fc1973", number := 13, suffix := "", textHash := "6d35c163dbe8fc0a36fdec181c2d6bcbfb0b5fdbd21d9876aeb4be2f57f84990" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 13 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f412396fc1973
