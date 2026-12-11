import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f40e829a20a56
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f40e829a20a56", family := "external-regulation-ff8080816f3cbb3c016f40e829a20a56", version := "2026-12-10", published := 19830312, effective := none, articleCount := 14, sourceHash := "5e2010cc2f8d14b6830cadf653d3f34d1b1030671c95e189a5ef4997021f4d4b", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 1, suffix := "", textHash := "bf8857e094fa8e79ea18f600b7120b3c7f782f783b968a27fd6e9603b1458c26" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 2, suffix := "", textHash := "2579d6e0cd75a151bd4f8295808933256afac27880da9d3919ea7c5def72c5f0" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 3, suffix := "", textHash := "a9028b608e4214eabb5f611a668ed4d0239971defa0f0139fdc90f5debb7b366" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 4, suffix := "", textHash := "839401132e0b9f110383b38514fe3ba7bce5afed6666ab0ea6dad058dc7a6cbe" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 5, suffix := "", textHash := "3a4f82bdd13a380c1292f5112a0c7473ed59ba864f5788fc258d810e1515ac7d" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 6, suffix := "", textHash := "5c47e48feba3df380382ce114a2fd70da114e902c4737433162b98bb86d9bfc2" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 7, suffix := "", textHash := "e2bdfdc84064fac0436cc7c33cb7b05a22bab65cbf1aae598f3f836b43580b66" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 8, suffix := "", textHash := "8165ad84e213876bd74c3133ff8cabf455db1e38a67278051e7bf54022debbf5" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 9, suffix := "", textHash := "f56169e76c2697103b60fa205eaeb7a026eaafa8d2cde8151a68a5944f29f03c" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 10, suffix := "", textHash := "628dce640b359261747d515c7ada980012c6e83832e0d1c983568b1279ce3d97" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 11, suffix := "", textHash := "7986799279952c74cbe4645ba2f44260486efe0319e9be32150a74fbad52231c" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 12, suffix := "", textHash := "dfb36f3727edc970595c6f4298f8783b2274c94461f2ae365e060a42eb1d33ae" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 13, suffix := "", textHash := "0e8707e7d1906cd3079874c01ba9828c359f290b05b08e03d124896fa3248acf" },
  { docId := "external-audit-ff8080816f3cbb3c016f40e829a20a56", number := 14, suffix := "", textHash := "7e79a00417da415930d18bbbd7648864a45a76cd41364c0ec4f135397350fdda" },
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

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f40e829a20a56
