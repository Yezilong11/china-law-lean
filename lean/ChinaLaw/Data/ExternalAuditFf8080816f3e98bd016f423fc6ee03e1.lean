import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f423fc6ee03e1
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", family := "external-regulation-ff8080816f3e98bd016f423fc6ee03e1", version := "2026-12-10", published := 20180628, effective := some 20180731, articleCount := 18, sourceHash := "ef55c822fea9d64be0eb0a5dc55711f111ca16ec55c33d926285f3943b44710f", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 1, suffix := "", textHash := "eedb92064f174ea6328bf1e765ba42aac8bbe9907954fd65b0b1a93715c9cbb2" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 2, suffix := "", textHash := "4fb84407885cee3bc581b8b803dac24671d3d8f2fc32f2ac51ebf68de36b740a" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 3, suffix := "", textHash := "89f65eae4c09bb1d58e3a64bf50584a6a57272809d8695fe356f77334ee7ebaf" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 4, suffix := "", textHash := "a412cf9c3bf658efc59206cabd240e14891018ce23cb6ff417794b35a0f63619" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 5, suffix := "", textHash := "02c3691eceebcf6453cb3f6df334ea4bb381d1e102fdbedddb01512885c9d5a5" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 6, suffix := "", textHash := "47f176e215bed14839ecbc689e6701286a5600040bade48d70bc67c85db845f5" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 7, suffix := "", textHash := "5a59c6e383c7721e785be595ae8df25fc2800e111995831827048df8576aa739" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 8, suffix := "", textHash := "51d54d033f8c1528e3715caec6af4034bef5a6ce9ed8f94e13b70e1f2b0c2f31" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 9, suffix := "", textHash := "2e1c0b8b65c13d6deabeac5215a6cb91544669ed03f75941e549e6b08c24911b" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 10, suffix := "", textHash := "d607a6b1db92e51debda063d3149711a858995b3f935f4d2ee866b410701448e" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 11, suffix := "", textHash := "bfc53e5cc7c3e8f3680ac9bc74ea7d1d3ebc52b1118d458d190477ae9c07f41f" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 12, suffix := "", textHash := "42851fffe0db26d5bde31cfefe58aeb878f359bdacf678288fa2030d0a21d2ff" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 13, suffix := "", textHash := "831da90debf69f8be1ed4d9445e43f10bf6e1881f0bed26fc7ecc6961c68d2b1" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 14, suffix := "", textHash := "32950159a4e874d7583415098314bf52dbbb72dc9487d80fc5992acd1f490e4d" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 15, suffix := "", textHash := "86d1bb5da6ff5b72fdff6b9268c319c61e8e7a58dcd9a837a7d136eaef498de6" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 16, suffix := "", textHash := "bc1becdd61ae3f7490d2f7fc824571dcbee9783fb885319dd24122d1c6cf2b61" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 17, suffix := "", textHash := "d79651a32be4cc10e2b4d218a056317d156f93cb979dd7e3ac2b03fefacd8673" },
  { docId := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", number := 18, suffix := "", textHash := "aba1e5a01d305309f0ef9ff37563c54fc7c7e1b4a9096ddcdba51d32302ad7bc" },
]

def references : List Reference := [
  { sourceDoc := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", sourceArticle := 6, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3e98bd016f423fc6ee03e1", targetArticle := 5, targetSuffix := "", kind := "implicit_same_law", resolved := true },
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

end ChinaLaw.Data.ExternalAuditFf8080816f3e98bd016f423fc6ee03e1
