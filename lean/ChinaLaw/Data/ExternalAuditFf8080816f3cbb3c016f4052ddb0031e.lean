import ChinaLaw.Basic
import ChinaLaw.Data.ExternalAudit2c909fdd678bf17901678bf736e30627

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f4052ddb0031e
open ChinaLaw

def document : Document := { id := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", family := "external-regulation-ff8080816f3cbb3c016f4052ddb0031e", version := "2026-12-10", published := 20071021, effective := none, articleCount := 18, sourceHash := "f09a42da8c8334fc0092e6a7a771e6cdec4596fbaf83c9f6998dc211793b6b04", subarticles := [] }

def articles : List Article := [
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 1, suffix := "", textHash := "5d98b41263a778592788740cdf72df5e403c0d69f7602f77a91f4913a67d1f3f" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 2, suffix := "", textHash := "08ed1bd0eb2d65eda76d79d5c2da735cf577d88edb49cd67b4e85a33907f7284" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 3, suffix := "", textHash := "37aa7fade9c301ca14b2c5eb9a8908abcf4d9951b97af3219359949185b7a757" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 4, suffix := "", textHash := "9ee95b4a04cf993df8f9dcd2af6f32626c6115a8321fc57d590aff7e6b425eda" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 5, suffix := "", textHash := "38846ac590ffa18ea9d49a3fe1df678e1ce80837776dde1170b090bdd6a3c1f8" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 6, suffix := "", textHash := "0923532a73aa0884cb87d2e81f0b447e1cda85253bc1639fa45b9fd5ef1086df" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 7, suffix := "", textHash := "6fb4cae4effad8fb214fbb827a52b33e419f55c1a6d3fa866906ea37a7194cba" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 8, suffix := "", textHash := "f09512b876e209dcc7830032b41137bbe26a80f78bc899a6ddd766476c803589" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 9, suffix := "", textHash := "7b3a3a3c75d1f3657a54d3d459fe19c9de74614b39a79de5ada61f3767ec5264" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 10, suffix := "", textHash := "80318daef14657ca56aa189fbf2a59a69a63a7c2a2a8e4c92c1047c70f7a80d5" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 11, suffix := "", textHash := "f93b86fb835057e4502f03aaa10969781107cd3c81ce761521812dfaccb1a722" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 12, suffix := "", textHash := "62a9aa5dd5b777408d088570492756b67307d42a967388164e83c76eff251170" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 13, suffix := "", textHash := "ee6c8a782d10f3d000d7dccdb5e7dd71c715e8012d93d1ebd1e74464a23fd4ec" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 14, suffix := "", textHash := "b5080252ec99aeedfcc2da163300ea93a51c31c85606edd7f4bb8a96c1fe22e6" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 15, suffix := "", textHash := "0d6db450a183b1576ec0c5f186e02196905471291c08a0d3740ede2b7059fbb0" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 16, suffix := "", textHash := "43c5b136d40ce2611d68f4668ea2a616fe977f1ff33042149cd3416147759970" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 17, suffix := "", textHash := "f3e5cef472c496df83e69d37db35194466ad317cbdcd4dfae7b3f6992485f955" },
  { docId := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", number := 18, suffix := "", textHash := "1ee9473f1371c36ab9a31d2ed4109212ff30151f3f9e5e348aff3b7622a6c432" },
]

def references : List Reference := [
  { sourceDoc := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", sourceArticle := 7, sourceSuffix := "", targetDoc := "external-audit-2c909fdd678bf17901678bf736e30627", targetArticle := 12, targetSuffix := "", kind := "cross_law", resolved := true },
  { sourceDoc := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", sourceArticle := 15, sourceSuffix := "", targetDoc := "external-audit-ff8080816f3cbb3c016f4052ddb0031e", targetArticle := 14, targetSuffix := "", kind := "implicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document, ChinaLaw.Data.ExternalAudit2c909fdd678bf17901678bf736e30627.document]

theorem article_count : articles.length = 18 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.ExternalAuditFf8080816f3cbb3c016f4052ddb0031e
