import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8081819cf9f396019d89be423b53a2
open ChinaLaw

def document : Document := { id := "external-audit-ff8081819cf9f396019d89be423b53a2", family := "external-regulation-ff8081819cf9f396019d89be423b53a2", version := "2026-12-10", published := 20260407, effective := some 20260407, articleCount := 20, sourceHash := "8e425c5775b76eae5f76a539e6a7707ea5bf507a1212d400f4c94ca32c6fd1f3", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 1, suffix := "", textHash := "aaf38b93d35f100d9415785111d3624edfd15114078319b121b2fc2817e1db9a" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 2, suffix := "", textHash := "c90e5b775b6f09638e9fedc71b955de3a5261fbbdfc65058c0f44d2dad67f9d7" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 3, suffix := "", textHash := "61e858fd3e4f24465c4ee9be19936de7847760d12982869bc9b8a0cc1a263c2e" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 4, suffix := "", textHash := "7e9445b1aec23ddc4c5ea706815ed487d0d869013595f7d891c2762069b77e06" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 5, suffix := "", textHash := "06b1ac8d996d8cf05c56e493fd50ecca899fc854bf1cb8fbf1f59364c5b47386" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 6, suffix := "", textHash := "5a2721a78afaebaa6ce1d71e0d7974c81dae7cdbead287964e3899e7fa166091" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 7, suffix := "", textHash := "b6fea00440afdf03959a2bdc49536d7304a2d7636e7fcbf30a3a9932470c7441" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 8, suffix := "", textHash := "745c776d67e5d9c663e9f7cf9113917791eb10772795a1d395408b81bb52192a" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 9, suffix := "", textHash := "866bf6e5e74447d42de3569c5c37cc54c3464d06cb58ab6ba7dea75898035c7a" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 10, suffix := "", textHash := "0f39ba8492b5624f1547bff48793bd93f314c49a1fd0e0f75b88ba335cbefd38" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 11, suffix := "", textHash := "a98dbb007308fe6170f806e971616d10dda3a54edcf87bd2c512c5f0271afa72" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 12, suffix := "", textHash := "aef18ca6b2ceeaca41e566a4c88e5d800e24ea529c42b0ffa37cc21107441b2c" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 13, suffix := "", textHash := "ae0004170d73507e107f1b4f5246996d4663f1431e79f749329876ad22347b67" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 14, suffix := "", textHash := "4c889b0f3b497103a732426d35df945dbbe6083a26b2c713b6f8823f1fbfea88" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 15, suffix := "", textHash := "966d8c2228ade5bcc6c4b0c5a490556947a6ba21922bf954b13b386b32ea02ba" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 16, suffix := "", textHash := "d7a74067279bc2dee1eb4e1d4313364f09cffc3b5b21cbcb89b859c8e039e303" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 17, suffix := "", textHash := "f435a61d407b564e068a473a1ac64799b9c605fc1fd0690e4d5a4ff0ba96b94f" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 18, suffix := "", textHash := "dbd045bdfeb38713fd3bdd08736a83d0d7e9af856adcfefda6d66066e8666389" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 19, suffix := "", textHash := "f47cdd0ddc0b8c2d33f47b3b9f5de9841968e90ebc375349e3861563e6b3ba44" },
  { docId := "external-audit-ff8081819cf9f396019d89be423b53a2", number := 20, suffix := "", textHash := "50c9e1c8279b7c72ade442e64fd16efd33f75e374296fdbf6c2702add181833e" },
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

end ChinaLaw.Data.ExternalAuditFf8081819cf9f396019d89be423b53a2
