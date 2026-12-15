import ChinaLawFormal.Source

/-!
# Source registry for the administrative-punishment prototype

Generated from normalized official text.  Only provenance is encoded here.
-/

namespace ChinaLawFormal.SourceRegistry

open ChinaLawFormal

def documentId : String := "administrative-punishment-law-2021"

def provisions : List ProvisionRef := [
  { document := documentId, article := 40, paragraph := 0, item := "", textHash := "f6c208eb32e9f3811dcf16c69cc83d4144f09cb901b475476c629eb0b618cf2a" },
  { document := documentId, article := 44, paragraph := 0, item := "", textHash := "cc42e019f5dd1d1b36d3bbfe92e78d8426ecb2177df3a731e531b8e277f59117" },
  { document := documentId, article := 45, paragraph := 0, item := "", textHash := "4be8e4e257be8d65e845b1ec75504cb88cae8c8e9543aebfce4fc85157e65cae" },
  { document := documentId, article := 54, paragraph := 0, item := "", textHash := "1e7a881f791e30a31c7b0c84182b8d36c61f32072bdbf1a831d85c67deb08bb6" },
  { document := documentId, article := 58, paragraph := 0, item := "", textHash := "fbaca869bb9af9f87f6f7bc806d5bcf0c9475870475fa31aee80573b5dc49702" },
  { document := documentId, article := 61, paragraph := 0, item := "", textHash := "51ae5693808e209c52f4715544a8caede03fec9794ca2497f2ad34212e66170b" },
  { document := documentId, article := 62, paragraph := 0, item := "", textHash := "e92f2d194f3a6f76c368c74da2e4fb9b0c30496f0fe605419e6f432cb242b6fd" },
  { document := documentId, article := 63, paragraph := 0, item := "", textHash := "ccb03070a8a756ed40013d821266c37a4ed352cd3f2856adfe5d8f71f8346d21" },
  { document := documentId, article := 64, paragraph := 0, item := "", textHash := "fb9ba53662ca6d6404c86d596280fbdde22c5542c5eb2ebe7d78b724daca193d" },
  { document := documentId, article := 65, paragraph := 0, item := "", textHash := "9f4485f6d54b894583df981e98799474b805c7de2dacb18d965e134b2cdc1929" },
  { document := documentId, article := 67, paragraph := 0, item := "", textHash := "fe33d106d081d6e58270afd90359431404181530e6e011615b23b486075aadfe" },
]

theorem provisions_valid : provisions.all ProvisionRef.valid = true := by
  decide +kernel

theorem provisions_count : provisions.length = 11 := by
  decide +kernel

end ChinaLawFormal.SourceRegistry
