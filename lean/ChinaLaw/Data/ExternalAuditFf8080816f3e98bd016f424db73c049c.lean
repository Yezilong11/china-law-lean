import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f424db73c049c
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3e98bd016f424db73c049c", family := "external-regulation-ff8080816f3e98bd016f424db73c049c", version := "2026-12-10", published := 20090113, effective := none, articleCount := 20, sourceHash := "a02752fa036e1967f2fb43c12316099397bec9b1ac383cf2104c46d200a00b7b", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 1, suffix := "", textHash := "336890c5086395eacabe43650951b4b09f62312df979618e83c96b24bd1572de" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 2, suffix := "", textHash := "e14e3df4864df2002ad8cccf62491b4aeb1e61e090205ad68d47a3cc2ddb03da" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 3, suffix := "", textHash := "7c8221ae822322209966a23b35b1f9b083f52a74e09bc7d3a0bae375f45b1ab6" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 4, suffix := "", textHash := "399cc251e63d1f9107d99a5485751eca5b4746a4fb9abc6c8b73cf2234f93633" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 5, suffix := "", textHash := "bd63fe55240e249cadede99a87a0cdc66f55a51f628f75eda2428681756a4499" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 6, suffix := "", textHash := "2f0a02fc73786c2d992195c2927a182549602844be6b4a0333cbbd6defe1d032" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 7, suffix := "", textHash := "d12923517e40089214c554f29c2889fdd3fdfb77ae519f9a43b2a85c15858b1b" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 8, suffix := "", textHash := "f70ac8b5e8ea72fb0a5abc65faa7b0c975a4c6d041e38d9a3617da7aaddabe79" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 9, suffix := "", textHash := "a811666028d05177445efee07a9d3cb5d7c3ec673d11b28e3a527f008800166b" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 10, suffix := "", textHash := "afa0a47b6fdaa8393a8e5d403a570f4df036c01d2acec88f513c6f0defcb125c" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 11, suffix := "", textHash := "116c7c7c40e64a3ef6fcb89ef327dc33717e3b1ec764d2f862b8bd2aee2a416b" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 12, suffix := "", textHash := "c989c648707c51e9da83c62619f6d0db58539503fdbdcbe6dc39010f24af5385" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 13, suffix := "", textHash := "b068604b8e0abc2e9e7de385ffa7cb624d0def1153cef4c82f6d588a3ee918dd" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 14, suffix := "", textHash := "c49a5e4713eca4facd6d37e993b1fcb214bced8f5816ae9b7bdc2e3c75f428f1" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 15, suffix := "", textHash := "66169308f651c26fc1da8660cc4a952c4b40f85c9398ff86504de284000aeea5" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 16, suffix := "", textHash := "a04b844b75c5cb5518360df481d00ec564c0c59bd5029f54b554d9c4007a1841" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 17, suffix := "", textHash := "308811fe3b6ff0a6c772e8a4bcc3bc69c7b437275f67f44602dfb4ff3032c204" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 18, suffix := "", textHash := "f73a0a5ee065dbff066bee9cd4d7c16682c44f0adb6aea51fdf575b3ec76cbe9" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 19, suffix := "", textHash := "4006010c7213b5eaa7276a073233f3adc22c68c73318880eb72be370f85ce246" },
  { docId := "external-audit-ff8080816f3e98bd016f424db73c049c", number := 20, suffix := "", textHash := "58cf04606d5670923a7b29f985bd0176ca6145b114c3a3757640dedf7cb3c3d2" },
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

end ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f424db73c049c
