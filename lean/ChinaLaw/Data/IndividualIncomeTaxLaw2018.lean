import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.IndividualIncomeTaxLaw2018
open ChinaLaw

def document : Document := { id := "individual-income-tax-law-2018", family := "individual-income-tax-law", version := "2018", published := 20180831, effective := 20190101, articleCount := 22, subarticles := [] }

def articles : List Article := [
  { docId := "individual-income-tax-law-2018", number := 1, suffix := "", textHash := "95a208b6b6a9c39374f1a11451ed07e8dd1cdb896b5316ab75617d2dde9f7343" },
  { docId := "individual-income-tax-law-2018", number := 2, suffix := "", textHash := "8e56064990ed9a79e70206902bd76a8369c11c62070fcd043afa8a1ddd46281a" },
  { docId := "individual-income-tax-law-2018", number := 3, suffix := "", textHash := "d6081e173e5e9cd7462df4acb22ece0fe5fcc97235a2992edbb95a03bebc3db7" },
  { docId := "individual-income-tax-law-2018", number := 4, suffix := "", textHash := "0284e50f344237b566fbfbf056f90998db4818a7b62d2a6a1d2623496e0caeee" },
  { docId := "individual-income-tax-law-2018", number := 5, suffix := "", textHash := "8fa44564294e13ad50bc8872a65c9abcab60005b41becf9f97b2c0b85557d608" },
  { docId := "individual-income-tax-law-2018", number := 6, suffix := "", textHash := "dccef188e24d49c39297e0ac9f8d6b4d5a7a03a5a329d55b1638a5f9fbb577ba" },
  { docId := "individual-income-tax-law-2018", number := 7, suffix := "", textHash := "0a644076c03e29df9ef1fad1c88f65af01bdc59b4b4e5338e95c5544737804fd" },
  { docId := "individual-income-tax-law-2018", number := 8, suffix := "", textHash := "b9a73e089bee11257d3d293d6c6040bebc448df9cbe03159f59db31dff2657f6" },
  { docId := "individual-income-tax-law-2018", number := 9, suffix := "", textHash := "aa760d7a4f2d4df5d3932cfe1e5d88a6eee73e728292c6133bf8d1d576c3161a" },
  { docId := "individual-income-tax-law-2018", number := 10, suffix := "", textHash := "fa6a2828f5f54559516a7a7d82730a9f563ceee4be435fd9d321f2429f0b20ef" },
  { docId := "individual-income-tax-law-2018", number := 11, suffix := "", textHash := "a38ccdc90dc24dd9b4cccf084be0719b1c4ba0460d7acc527ee2d80e3205b76c" },
  { docId := "individual-income-tax-law-2018", number := 12, suffix := "", textHash := "7b8ff306e08bfdd7320f0096d1f7bee17ed6dc4311530801d7f50867a89350ee" },
  { docId := "individual-income-tax-law-2018", number := 13, suffix := "", textHash := "96a68fb1b6c27438512595b5443711275de0734830a80e2307ba6c89e09eb391" },
  { docId := "individual-income-tax-law-2018", number := 14, suffix := "", textHash := "9058f1f1170f39ce03181f9559cc956030b6e4a7280ffbad85cd8fb6e661be1a" },
  { docId := "individual-income-tax-law-2018", number := 15, suffix := "", textHash := "86139ac3c0a31ca09589bfc5ad44a3428ffee22f3db4a0c0354ade17ba806c7f" },
  { docId := "individual-income-tax-law-2018", number := 16, suffix := "", textHash := "10c5bd33156d76d9b0ea380abde18d50b9ad07cdf0e8ae5a79a128070d9ca584" },
  { docId := "individual-income-tax-law-2018", number := 17, suffix := "", textHash := "550f9cf6d37ce1bc37c7d63c4776c7268c55035337b36bb1ce5e8de5877451de" },
  { docId := "individual-income-tax-law-2018", number := 18, suffix := "", textHash := "9964c66daa66f2243418c833f593bb64a18c2e92b4c5446fe96accdcd74e91fb" },
  { docId := "individual-income-tax-law-2018", number := 19, suffix := "", textHash := "735f2d9d0ed9175f4e3cd2cf46e4cc0c3fccde9d9822f9e5a1629487c449a1fa" },
  { docId := "individual-income-tax-law-2018", number := 20, suffix := "", textHash := "144f4077d4272963cfb6db90118012f0f33f698b9d28f29047d58fa7b7c974c7" },
  { docId := "individual-income-tax-law-2018", number := 21, suffix := "", textHash := "e06743cdcef7f3d83168a9f12d3c2bf6941530a17fc4029a3ffaca580c01a0ee" },
  { docId := "individual-income-tax-law-2018", number := 22, suffix := "", textHash := "a9851bcc376701498fdfccfe603603ccdf1be8f53727d2ffa8a995e88cd791da" },
]

def references : List Reference := [
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 1, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 1, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 2, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 2, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 3, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 3, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 4, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 4, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 5, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 5, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 6, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 6, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 7, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 7, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 8, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 8, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 9, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 9, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 10, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 10, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 11, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 11, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 12, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 12, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 13, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 13, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 14, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 14, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 15, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 15, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 16, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 16, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 17, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 17, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 18, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 18, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 19, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 19, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 20, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 20, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 21, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 21, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 22, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 22, targetSuffix := "", kind := "implicit_same_law", resolved := true },
  { sourceDoc := "individual-income-tax-law-2018", sourceArticle := 22, sourceSuffix := "", targetDoc := "individual-income-tax-law-2018", targetArticle := 6, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 22 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.IndividualIncomeTaxLaw2018
