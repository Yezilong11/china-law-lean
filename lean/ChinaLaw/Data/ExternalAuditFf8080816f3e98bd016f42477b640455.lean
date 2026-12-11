import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f42477b640455
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3e98bd016f42477b640455", family := "external-regulation-ff8080816f3e98bd016f42477b640455", version := "2026-12-10", published := 20020513, effective := none, articleCount := 20, sourceHash := "d9572459c35a2dc9891d275f9dd479090b09f2b1282c737443220f6c0f6ae71f", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 1, suffix := "", textHash := "a0b611295c4bb72080db3ba79a5814c0c925c3e96a91757287c689914359e46d" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 2, suffix := "", textHash := "cdbe7bd3663646956b84492b96cc246ab0ee8507ad9c0225e83f981d4462473a" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 3, suffix := "", textHash := "f8b01e45a0282cb94102c4813b384f043671745df7b3bba140d58af2e4dbdad7" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 4, suffix := "", textHash := "4c0e0b527636f6f56449da5d8d3dec818db7c6c652aca10c813a1ec705b60a47" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 5, suffix := "", textHash := "68656e242b92e8f41a9248a819545892aa49f1fb984918a1a69664a24b7f10ea" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 6, suffix := "", textHash := "8a82cc3defcbd6436240bc298be5bb47d6879a7ccf594a76a2f575ff8e102bda" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 7, suffix := "", textHash := "8674c339e53456a7bff0b350cee394d7b3861e1f1c59d997beaf979000c68d13" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 8, suffix := "", textHash := "65f9195ec16993087fc9d5128e1208f04bafc32da6e6b57aab8d2d3f78a8f8f2" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 9, suffix := "", textHash := "a1785018ec92ddbb80c284212c1f4ad1b504e53a5ff999f694ce0e8c3e21c913" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 10, suffix := "", textHash := "da8d161295e6895936f0f82e61a9c6064b84a42dcbfa6ac008f584e05bc161ff" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 11, suffix := "", textHash := "dcbc22098542394e36d0b5beee506d7e61e7be1b636d93517b072ae807446779" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 12, suffix := "", textHash := "68ba591c6a2d41c5b0cc3ca1561cfa364c9140560127e19cf432da24b88504ae" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 13, suffix := "", textHash := "1585a14e7e39aa84f0a99b64845e8e6edebcc51d6f6c4708b679583825fe6684" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 14, suffix := "", textHash := "4f2f6634c951a60e2df3f79d72b0555df4721b529cd7ffab51bf514b30b48832" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 15, suffix := "", textHash := "0ff5643de1ca7cb3d701b0276cf87ee95ab8dcd3e69f69a5650f7c36c68eb491" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 16, suffix := "", textHash := "ade5b93e718ddd1dc9daf82ab888167966afecb70bff8b045ef8e4f614e95188" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 17, suffix := "", textHash := "a2a0b635287b20ce2a8137e1167095f80ede259385920d496d0f912c247dde5f" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 18, suffix := "", textHash := "1db0f7eb7bfa966e03cee023b37f3f0aa902b7e88715a2a99272fae56290c812" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 19, suffix := "", textHash := "eff5907e63cfe29157b40f280e0e6e765e78a7c8f1979e116535a1fe700007e6" },
  { docId := "external-audit-ff8080816f3e98bd016f42477b640455", number := 20, suffix := "", textHash := "ad16d058396ac22225bdc00f267116a8ac799fda68ffde80a1fcb55e5125a685" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 20 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f42477b640455
