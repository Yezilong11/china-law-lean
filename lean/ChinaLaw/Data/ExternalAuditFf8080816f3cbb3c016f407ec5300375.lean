import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f407ec5300375
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f407ec5300375", family := "external-regulation-ff8080816f3cbb3c016f407ec5300375", version := "2026-12-10", published := 19780629, effective := none, articleCount := 10, sourceHash := "5f807f5d9e07e3977cf7c386d5e86a5d1837a9de88e903591e01ace6fbd12da5", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 1, suffix := "", textHash := "542417287d373ab6d939687f82d1c85f3aa7d60cbb7d61da206fe7ecd0986d42" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 2, suffix := "", textHash := "8dea90740cab3551a298a325e94482548d9b0bd171c84881add2e11018382b18" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 3, suffix := "", textHash := "4833c6ec3cdd274863e5f5e0e5d6d348b622deada348b870ecc11b746c671ecb" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 4, suffix := "", textHash := "a79ee4bd094f88bb4a718f4ad98509301abb37a4226a6ec0d221cba0dcee7a15" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 5, suffix := "", textHash := "24a26b71db6f1055345990e749c3f206f80d2e160159399aad8b95388806416f" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 6, suffix := "", textHash := "ed12f87f3dc9d867e0b789648d46b55d1828b8af850a545e95b8850e82d0137e" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 7, suffix := "", textHash := "6822a80837432875a952984516e3bea7a0b866fee8b5e2dd48c8cebc61fb7094" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 8, suffix := "", textHash := "3bdb69760e43b778592a79a990ea8a6b60428d781eac89b7b23d191432698d37" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 9, suffix := "", textHash := "851bef9ba634dddc6f26911da86860a25c0226f4e13d972114d41a37ce3ad1e7" },
  { docId := "external-audit-ff8080816f3cbb3c016f407ec5300375", number := 10, suffix := "", textHash := "51b12e19634dd6be7eb4fa9af90dfcbc0779b18c944b1c1e442aeccba7520b48" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 10 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f407ec5300375
