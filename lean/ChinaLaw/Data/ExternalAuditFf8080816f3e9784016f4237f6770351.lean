import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3e9784016f4237f6770351
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3e9784016f4237f6770351", family := "external-regulation-ff8080816f3e9784016f4237f6770351", version := "2026-12-10", published := 20180918, effective := none, articleCount := 16, sourceHash := "aba2c5e30a297ad01bde5aab783f28bbfbea556174194ec37a3a9141d0533111", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 1, suffix := "", textHash := "537b089f13fedb55032a10ab6857ffa6d07497ff31768e647409e76503357635" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 2, suffix := "", textHash := "01353cc0df1a47b547216110602e60c23ddd6ddf476960314662f65698a8450a" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 3, suffix := "", textHash := "141819a6b26e96e3e3db474b12036c564775a2d8427fcce4f666dbc73db158fa" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 4, suffix := "", textHash := "75ea067771c4e12c830f4a8fba32222e17b173d60979c02b2cf3eaf0b797ac79" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 5, suffix := "", textHash := "d87bbda865413ed61f57fba1ba5f8add006fc6adaaf95200ea79ad66a030a3a6" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 6, suffix := "", textHash := "c14db6f62e01ccee1c6691712b4f6ac12fb2a91ef838af039af0ed4d055db958" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 7, suffix := "", textHash := "d4fbd9b85fbf0c29a96c78118bdad73bbf94bfdbd222fc6b9526dcf6aefcf711" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 8, suffix := "", textHash := "980ef243a0ad33f2c5290465c99c11bf6be69909f1ae31c8af159690611deb6f" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 9, suffix := "", textHash := "8fa76e1f4a581e107b0911ee654f549986cbf4531f8ff0ca3f95860af83bec14" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 10, suffix := "", textHash := "703378c6ed15b99f742fac1c809fe87bb23b08d631e9d610a360f08256ff26de" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 11, suffix := "", textHash := "55fdc38bb255538503ca489487f5761dfaa58a8570e67c57ef1ba6adf9dcb1b7" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 12, suffix := "", textHash := "d828c5a7a4b8ab021bd5e64090fb24365ea4b41ccc1065e558206b29bd757602" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 13, suffix := "", textHash := "b7b58c145012392ba8d82fed93b5cbff6fa56dbd9312f6ed123a6ba7ef89b46a" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 14, suffix := "", textHash := "41296829f7ce84a9d24c69e53c6f01a5a9a24fa4953e99489f4dd86202419f0d" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 15, suffix := "", textHash := "463c1f2eccd91495fc7a4450506385885ff1bce7e9ec827e55adf3a5e0b63ab6" },
  { docId := "external-audit-ff8080816f3e9784016f4237f6770351", number := 16, suffix := "", textHash := "79ed0e2ec8839f6f8dc3616eb79fd300dfd125a4e0d81ce26ef035e33e45b74e" },
]

def references : List Reference := [
  { sourceDoc := "external-audit-ff8080816f3e9784016f4237f6770351", sourceArticle := 8, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3e9784016f4237f6770351", targetArticle := 6, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "external-audit-ff8080816f3e9784016f4237f6770351", sourceArticle := 11, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3e9784016f4237f6770351", targetArticle := 8, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "external-audit-ff8080816f3e9784016f4237f6770351", sourceArticle := 11, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3e9784016f4237f6770351", targetArticle := 9, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "external-audit-ff8080816f3e9784016f4237f6770351", sourceArticle := 12, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3e9784016f4237f6770351", targetArticle := 7, targetSuffix := "", kind := "implicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 16 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3e9784016f4237f6770351
