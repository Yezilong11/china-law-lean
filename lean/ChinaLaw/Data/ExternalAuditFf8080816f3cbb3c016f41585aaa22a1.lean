import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f41585aaa22a1
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", family := "external-regulation-ff8080816f3cbb3c016f41585aaa22a1", version := "2026-12-10", published := 19930801, effective := none, articleCount := 17, sourceHash := "de4e5c1e5b96ea7a0e620915af0eff463de92548246a64fe5113edcf3c763893", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 1, suffix := "", textHash := "78ebebf6875b177e7d0961e16b5394fe3cd36ff8d54d2fa4a8adcf163bb9fc97" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 2, suffix := "", textHash := "6f3563ef906c78ba25b7d90fc585a0679311ca186010a3f8fcc4cbb733245682" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 3, suffix := "", textHash := "4fd43106442e92495f90c98b52b6fe024f742a36bdb3a8237082699c025639d3" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 4, suffix := "", textHash := "42756e23e1e832e681494b5010fed5a9fbacb22cfa957016c52b7a97957a2f69" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 5, suffix := "", textHash := "459c4fac247265bebb89bd18f5a3bc56a1b7a71b8a1ebf263676bd3f40d3dd08" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 6, suffix := "", textHash := "69d545189071a37df55873692a2e15eb43b0bdd9f14556ab7d3aa14642fe5703" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 7, suffix := "", textHash := "276cf60ef346ad67e41883ed15ecf9b20b9225dde8f5608bd9fedce575152e99" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 8, suffix := "", textHash := "fa622350f6b9a7d4254f756b515e33878583bf9393f2d904675c2879fdf5c6be" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 9, suffix := "", textHash := "6279ba0ff14bea3e17d9fec9a353fd2e5c4fd189cc926db2326b230f750d6d51" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 10, suffix := "", textHash := "8ee8404ec3913ef9544e1f5f9f890823eddccae79e76bcae133f5d8dcb833ba8" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 11, suffix := "", textHash := "80d21354359c98cb47def9a3ecb88e9c039e6cbd9bedb602d96aa5cfbc8a1798" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 12, suffix := "", textHash := "8f9d47a880fb0e0b1a881c5422f21b9df1e525e5b15bdbc551f95266b50cb72e" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 13, suffix := "", textHash := "cbd9b8f64a14b9891092a3ad28a475127ec9b660ce5194217dc40f9d3eefa37d" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 14, suffix := "", textHash := "0ade3a17e3e70cd7d451f6c2ba16b681a091850321a7875a81ae8135b4022a97" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 15, suffix := "", textHash := "a139f3174097bc8f3ebb526780778c90ee84071546213c3616dbbbe4c3a570e1" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 16, suffix := "", textHash := "dc7579b6ebc6d5616664f47f477555bf866f9b9be8aa61245edc14b415fc9852" },
  { docId := "external-audit-ff8080816f3cbb3c016f41585aaa22a1", number := 17, suffix := "", textHash := "74b6acb0851c3f0745435f00f128630ae68141480cff9e6022fa3b8767b412f8" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 17 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f41585aaa22a1
