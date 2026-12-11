import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f420698f00316
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3e98bd016f420698f00316", family := "external-regulation-ff8080816f3e98bd016f420698f00316", version := "2026-12-10", published := 19640608, effective := none, articleCount := 12, sourceHash := "4c16685c414da42426b3bb5ca4cf5a5183b01edfd302c5ddf290b1cec72301d1", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 1, suffix := "", textHash := "54f5bc1af9912b11c8da5e8b532d261ec5e5ed778b22e831df839c73678be906" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 2, suffix := "", textHash := "701369819081188dfb91f1b40924a0b5c056f5813cf0fe5ec436442ede81778e" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 3, suffix := "", textHash := "4c3287abb4d763cdc6a8acd850804d3246d6b91f65bc5e73771197471eed0e1f" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 4, suffix := "", textHash := "e399a9b12fcc4e99cb5c7ed38d6b896ea841cab9d3d27635fc575d5adb1c0f0c" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 5, suffix := "", textHash := "1094ae83ecc594c3b9ad7ba5103dddf61ecf678f0a33c23ab19af8bac5a3440d" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 6, suffix := "", textHash := "ff8e81c1fb3ca558c7edade9d881abf4cf4b960445f58036862fb62d053df051" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 7, suffix := "", textHash := "26da80ba075d02f24a20ceaab9bb4e82cded2b631737663d0809e6136abf3947" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 8, suffix := "", textHash := "110a5087743b9474c534f30b48d08c55b421887b5e63067274e2e8678d2fd9e5" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 9, suffix := "", textHash := "c97812041f18017460d9b04205b98d26f2b664d0ec1c5abc23da3b2508e70fcb" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 10, suffix := "", textHash := "c7715f28ce3fb0eff69b016138402a147b711847aeb839524442946f1bfc1960" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 11, suffix := "", textHash := "ae6ad9548dca9cb07989f7e87f345731eb021233077fa0170aabb721c56ea61e" },
  { docId := "external-audit-ff8080816f3e98bd016f420698f00316", number := 12, suffix := "", textHash := "0e30b9c68a38168c94664f2c892b6b3d4957f23962a5d995e2f8fd50e7e4f689" },
]

def references : List Reference := [
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 12 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f420698f00316
