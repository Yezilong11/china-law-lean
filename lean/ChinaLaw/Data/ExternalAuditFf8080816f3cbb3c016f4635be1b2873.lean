import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f4635be1b2873
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f4635be1b2873", family := "external-law-ff8080816f3cbb3c016f4635be1b2873", version := "2026-12-10", published := 20190826, effective := some 20200901, articleCount := 17, sourceHash := "550a798fe179878653104ba4e2b424cd113350c49f0162a148af9e63fac5f5fa", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 1, suffix := "", textHash := "dfb4f03ee51c527e927ac378e04f84014ca53e982a61167f3084f4c50997a29a" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 2, suffix := "", textHash := "a831f1bd0d6bf6f132c6f053d311c04a61b5c769ed850387cbbdd6fec3d2d22f" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 3, suffix := "", textHash := "d16ce70d42a8b4035a3dbeb3fef2ba8a44a0dc9f4ed3f59e0f71c5cc405093f6" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 4, suffix := "", textHash := "964ec424a75cb089b2460d04d646856ccf6347b42a0e5bf86bf128029b79d32b" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 5, suffix := "", textHash := "756d147a15cf6c2a72c17a793d7a0bcb29411431ff1bcebc9ce2d335e41a1ec0" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 6, suffix := "", textHash := "3c40a87a4eadfb9be02e81677a15bec075c0fdecaf03502ad6ebd2bee7bb768e" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 7, suffix := "", textHash := "96e7c1feabac43b688fa5f2b8ba996c433cfbe6d05554b2addf71fe4d0519292" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 8, suffix := "", textHash := "d8d95ae00916acdfe37a480138a125ce42fcfde37a80395cbcd24a2198157474" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 9, suffix := "", textHash := "4e8cbfe35ca1f757e9a17f651a32bc4d65982592cdb87ff48849ca9d5b443074" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 10, suffix := "", textHash := "7c5ed066f9fa94539471a8e18c9319a8d45da470b94043001c014d7e87d73971" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 11, suffix := "", textHash := "dbde6a20489d8137a871e0e0bba550f4ce19c354eb06c00852b1b3efa76c8bd3" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 12, suffix := "", textHash := "0cf6f809fe38e474c8abf8658dd1ea48c313637fefa22e0a1c55cd6f08652b62" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 13, suffix := "", textHash := "2e736560fabc1ca54e072c7c75881c5c52dee5baf4686fce63c156e78d8c8d3f" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 14, suffix := "", textHash := "fa289dd50d072e8f335629a70b988bb3df698c2eca8d2c3e2aa56a3b786788a3" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 15, suffix := "", textHash := "60db383890b7faf840ecb19f04571b0404a751b9ca414f1f1ba5d3ba6a9fcd18" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 16, suffix := "", textHash := "5a4f944cf5ad5c9153381f35e754500521705fcf392d8b671c7357ea629196e4" },
  { docId := "external-audit-ff8080816f3cbb3c016f4635be1b2873", number := 17, suffix := "", textHash := "c21cccb4b49375c7cc4c401a00ce1a31699c67d91ac3870e0e4a2fa8ff7913a2" },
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

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f4635be1b2873
