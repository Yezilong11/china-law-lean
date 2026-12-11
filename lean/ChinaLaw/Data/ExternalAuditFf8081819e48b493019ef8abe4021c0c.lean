import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8081819e48b493019ef8abe4021c0c
open ChinaLaw

def document : Document := { id := "external-audit-ff8081819e48b493019ef8abe4021c0c", family := "external-regulation-ff8081819e48b493019ef8abe4021c0c", version := "2026-12-10", published := 20260331, effective := some 20260331, articleCount := 18, sourceHash := "4f139abb954fecda6c5691e6e3ca1e69613d5778d98b4bbc763ef7cc9f289b61", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 1, suffix := "", textHash := "c9440c1855e8a291fd357454a9eefb2eb0ddcfb0ffc279de347e6335680782c9" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 2, suffix := "", textHash := "1d73a964836ef1888fac7ff16e438c306c8d2e8ec56f2029042b5eeb25d408c6" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 3, suffix := "", textHash := "2be91d61ef11dc9269a2f279dadde597be2e4d64820e773f5581328e9817371d" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 4, suffix := "", textHash := "d39407902d230e505a05b4b7db18572a69aa5f59eac13b67ec02f6ec3e1c98f3" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 5, suffix := "", textHash := "f141256bf027faafe09d6d6fbbbd6b00603f7ff92a73f7e14cacdffea735b451" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 6, suffix := "", textHash := "37a8ffa0ff9924b43974312b53ddfa8ea5437703ad80d8bc28af40cee1c01a41" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 7, suffix := "", textHash := "3ee75b85710fe671c03bdbb3b009d3990de48d18ff60d5bc2e9d5a8bbbe4eded" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 8, suffix := "", textHash := "0497e8f42effc0e6663eea0410a73759a5a74abdda193205ab58716c08c2d712" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 9, suffix := "", textHash := "dde60eb556bf64a7153508928b2e645d69bb1ebaa7a8386d2af858f18a948251" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 10, suffix := "", textHash := "7cf585bd79f3bc97580500b47a9014cf66b9535cc42b465d3294ce86a5948aca" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 11, suffix := "", textHash := "5992301ba074dba9e7c2f4aaba578aa8ed431edb1ed556229fc4fd7f75ec6579" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 12, suffix := "", textHash := "16fdd9cbbbb4c44022b15211a1a823ae02ace72b5183342498a2cd619f13a761" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 13, suffix := "", textHash := "34625868ec8d100b4ae09e9a958e5fedfe4b03fc3fb8e8419fb9e0bca0d6104c" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 14, suffix := "", textHash := "97e6d0edaedd9eb22d843fb3a46f5b9e7d0e76a38e549251fde5bbef399f1f0f" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 15, suffix := "", textHash := "df366acf42149e4b752c8846599b32e83c21e1021a357d8a0c6f593d08bd89da" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 16, suffix := "", textHash := "8286dfdd7760f54278710b73bcde7ee765df4b1911d3e878335a5d65ccc3a453" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 17, suffix := "", textHash := "eb51451e0280ae15b92edc5a41b5ee923515f6a2e7c23c63a0f9964ad9b409e6" },
  { docId := "external-audit-ff8081819e48b493019ef8abe4021c0c", number := 18, suffix := "", textHash := "71bd5d0c557229680c63f10c076198491ae7a29e92930c644d376236924d0466" },
]

def references : List Reference := [
  { sourceDoc := "external-audit-ff8081819e48b493019ef8abe4021c0c", sourceArticle := 16, sourceSuffix := "", targetDoc := "external-audit-ff8081819e48b493019ef8abe4021c0c", targetArticle := 14, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "external-audit-ff8081819e48b493019ef8abe4021c0c", sourceArticle := 16, sourceSuffix := "", targetDoc := "external-audit-ff8081819e48b493019ef8abe4021c0c", targetArticle := 15, targetSuffix := "", kind := "implicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 18 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8081819e48b493019ef8abe4021c0c
