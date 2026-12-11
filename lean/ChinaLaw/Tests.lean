import ChinaLaw.Data

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-!
# Mutation tests for the verification kernel

These theorems are deliberately small and adversarial.  They show that the
same predicates used on the real corpus reject broken dates, duplicate article
numbers, numbering gaps and dangling references.
-/

namespace ChinaLaw.Tests
open ChinaLaw

def badDate : Document :=
  { id := "synthetic-bad-date", family := "test", version := "1",
    published := 20230101, effective := some 20220101, articleCount := 1,
    sourceHash := "synthetic", subarticles := [] }

theorem bad_date_is_rejected : Document.valid badDate = false := by
  decide +kernel

def duplicateArticles : List Article :=
  [ ⟨"synthetic", 1, "", "a"⟩, ⟨"synthetic", 1, "", "b"⟩ ]

theorem duplicate_article_is_rejected :
    ¬(duplicateArticles.map Article.key).Nodup := by
  decide +kernel

def gapNumbers : List Nat := [1, 2, 4]

theorem numbering_gap_is_rejected : contiguousFromOne gapNumbers = false := by
  decide +kernel

def danglingReference : Reference :=
  { sourceDoc := "civil-code-2020", sourceArticle := 1, sourceSuffix := "",
    targetDoc := "civil-code-2020", targetArticle := 99999, targetSuffix := "",
    kind := "explicit_same_law", resolved := false }

theorem dangling_reference_is_rejected :
    Reference.targetMissing danglingReference Data.documents Data.articles = true := by
  decide +kernel

def validReference : Reference :=
  { sourceDoc := "civil-code-2020", sourceArticle := 1, sourceSuffix := "",
    targetDoc := "civil-code-2020", targetArticle := 2, targetSuffix := "",
    kind := "explicit_same_law", resolved := true }

theorem valid_reference_is_accepted :
    Reference.ok validReference Data.documents Data.articles = true := by
  decide +kernel

theorem dangling_reference_key_is_rejected :
    Reference.targetKeyMissing danglingReference Data.documents = true := by
  decide +kernel

theorem valid_reference_key_is_accepted :
    Reference.keyOk validReference Data.documents = true := by
  decide +kernel

end ChinaLaw.Tests
