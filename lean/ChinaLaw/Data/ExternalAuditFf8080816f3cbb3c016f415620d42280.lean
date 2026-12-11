import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f415620d42280
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f415620d42280", family := "external-regulation-ff8080816f3cbb3c016f415620d42280", version := "2026-12-10", published := 19881227, effective := none, articleCount := 14, sourceHash := "b113b1ec672febdc56008a6747765c2a0d3f353ddff7ac350239aaa550db0cee", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 1, suffix := "", textHash := "4d31ad72ded87707f25e983b708284e5b46a661f7eeec9303bc523ae6f0c7bee" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 2, suffix := "", textHash := "d10e487551b823a5d7b3da2e6f4d8213a7f46d676c7c5562c02f87c076727c01" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 3, suffix := "", textHash := "a665ae72dba13d4ab66365a99faa76a9ad6cdea4935053e603582349c3ca8d12" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 4, suffix := "", textHash := "a3eae6c77811a098249b81183ea8d9e7a0ad911fdc90229aca1d4473234e5a48" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 5, suffix := "", textHash := "81b0bd71380a54dd4a1d39a3eab052cb51b5cd370b04ee977dce6dd8ae3a9e06" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 6, suffix := "", textHash := "478986641d4567e62eb6ba8d16991168f544f6838f775000b71dfd44b1e53715" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 7, suffix := "", textHash := "e8a9257fd1e298db29e3520b9b1bc9bb97dec9baf3d20ccc450ecce4e487f5a6" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 8, suffix := "", textHash := "a64cd1b2332a21bec99b9c24212820eb4e0e5c0adfcbdb5cb23ced197b9b8963" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 9, suffix := "", textHash := "b90386663a97e9ea18e90d839d46abc5395bb2881a0b978356a0a3a9d28a335d" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 10, suffix := "", textHash := "b674effac455778a0007d73d260301980c2e1ee7b58e54c1301ea875aef7e37b" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 11, suffix := "", textHash := "96affee9156d43f789af69bf2d5e6915f627ac838d67aaea0fc9315075142604" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 12, suffix := "", textHash := "57db52a7b888f733a326c4449e3c43ab575d15269b9d259c590ea69d765e6685" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 13, suffix := "", textHash := "d30bc37cbdfc6b6504efca3bbf6f987a29a47177295bef8db37983fdca742994" },
  { docId := "external-audit-ff8080816f3cbb3c016f415620d42280", number := 14, suffix := "", textHash := "95494c66d9518d168fc7b386d3fffdc32c57fcad3fe9a41337ac817fac6787a7" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 14 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f415620d42280
