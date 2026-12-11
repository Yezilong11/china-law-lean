import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.AdministrativeLicensingLaw2003
open ChinaLaw

def document : Document := { id := "administrative-licensing-law-2003", family := "administrative-licensing-law", version := "2003", published := 20030827, effective := some 20040701, articleCount := 83, sourceHash := "53ff7d818f3b37eb2da8858c27c9f2bd30d56b23b9348a1b4c9ed27b43983c7f", subarticles := [] }

def articles : List Article := [
  { docId := "administrative-licensing-law-2003", number := 1, suffix := "", textHash := "a79333b134f1c95074581308f844e8b61719cfa52c315e430b1b56fd019c9d3c" },
  { docId := "administrative-licensing-law-2003", number := 2, suffix := "", textHash := "095df4ab2521e9bc416ca64175d8b399da0049dde699693f91188e03186e5455" },
  { docId := "administrative-licensing-law-2003", number := 3, suffix := "", textHash := "b2023d436b58519ccf13ebce73165b56c10e6033d6e7841e167281d3459f96ba" },
  { docId := "administrative-licensing-law-2003", number := 4, suffix := "", textHash := "a79228e6bfaad0c17427bb10921d89fe3d10d0d8a22d146b6578d45f4b2f61ca" },
  { docId := "administrative-licensing-law-2003", number := 5, suffix := "", textHash := "1d5d566ec2f467a8e4d352f40bbdf86656a42934a9face53e5c7efb2dbfb4880" },
  { docId := "administrative-licensing-law-2003", number := 6, suffix := "", textHash := "3b02a1fe184073605b32860b9c9edb4dadf2a114e85ca86a8d710ef0a71107bd" },
  { docId := "administrative-licensing-law-2003", number := 7, suffix := "", textHash := "4d57fc20d0237e37cf4a70629f32160168d61deae462836ea490e228614a6eb3" },
  { docId := "administrative-licensing-law-2003", number := 8, suffix := "", textHash := "742d223a0daebabd73f9dc79128338a18597a8538df2c8a39e7a4025205cc373" },
  { docId := "administrative-licensing-law-2003", number := 9, suffix := "", textHash := "41da6cb58cc7228c699efb94d34c01cd13d2bb1d3cb73c0ed3fb09c9c2ff173f" },
  { docId := "administrative-licensing-law-2003", number := 10, suffix := "", textHash := "705717a06c8e367ab708127ad8580a6989ac72264ec3eed24bd84505f87ee436" },
  { docId := "administrative-licensing-law-2003", number := 11, suffix := "", textHash := "c49223cf45c931045ecac7224fb006ba0861ec7911acf8407c6853ca8c1c68fb" },
  { docId := "administrative-licensing-law-2003", number := 12, suffix := "", textHash := "a4abf20035957030db2cfeccd3ea0e24730357d2b25866ab3639ab360cf09767" },
  { docId := "administrative-licensing-law-2003", number := 13, suffix := "", textHash := "4555244c3afc09b532f58f8b5036b5104fb0b5de2abdb5ba5a995ce95eb31729" },
  { docId := "administrative-licensing-law-2003", number := 14, suffix := "", textHash := "6d5578add1d8d6d2785062a97327a080837bd94a02bf780b086cf41bde53f92d" },
  { docId := "administrative-licensing-law-2003", number := 15, suffix := "", textHash := "e688dd095265bcf5a32ed27f21927d9c34c6846ba97388a5a4f370a12f9ccb38" },
  { docId := "administrative-licensing-law-2003", number := 16, suffix := "", textHash := "13bbdaa3681d12d1b82d28b7cda48565bfee72d670b07ff279efb19ddb288205" },
  { docId := "administrative-licensing-law-2003", number := 17, suffix := "", textHash := "2a19c420f5a8e0af64a18d108b8a574608e0b9c80888594b94b453c8f4cba3d6" },
  { docId := "administrative-licensing-law-2003", number := 18, suffix := "", textHash := "9f95c6d04d1b6de132b70d4f967a5967967b45adc163e107f2941f0083924efa" },
  { docId := "administrative-licensing-law-2003", number := 19, suffix := "", textHash := "d97199e655a75a2bcb24085bfc5ba8b55be9117f8f8263a59260a289ffc14e88" },
  { docId := "administrative-licensing-law-2003", number := 20, suffix := "", textHash := "378a0f5aa4c0f7c8db9acf71d543a9c3ff89ce83e0bc5cb0b60aa1caf5be879f" },
  { docId := "administrative-licensing-law-2003", number := 21, suffix := "", textHash := "3da6fedc96260785a4b02af931ca5d29ff3c2e3e12d140f1c9651e016a3fcf40" },
  { docId := "administrative-licensing-law-2003", number := 22, suffix := "", textHash := "8ea945170063db5cd50dc839b5d3bc0b16ee96c27b3f1defae2f9aaa60cd5f4e" },
  { docId := "administrative-licensing-law-2003", number := 23, suffix := "", textHash := "dc07ebb19a4817f861a0b3b4b2bf22efee3f7ae1d38746bfaa4d8361c72f081b" },
  { docId := "administrative-licensing-law-2003", number := 24, suffix := "", textHash := "d47d2d9f434a3948e5723745044caf385204cfbb42f2e2874f6a6ca1a30e97eb" },
  { docId := "administrative-licensing-law-2003", number := 25, suffix := "", textHash := "fb763af938b880ce7139f6f2b8ff7fb9f7112151f316019226712da48dd19cf4" },
  { docId := "administrative-licensing-law-2003", number := 26, suffix := "", textHash := "7f7cc37da164f95301cc7db30aa1cf4dcc253be19ad9609927d139db524792a7" },
  { docId := "administrative-licensing-law-2003", number := 27, suffix := "", textHash := "8b5b9ff101b66b0b578e1f1096eac7e762311b103726d1e3b7ff8c435cbe2492" },
  { docId := "administrative-licensing-law-2003", number := 28, suffix := "", textHash := "8770d98d90ace14fbaa3895089f19d660d161b1a8030dc9aa317fa4d503cce3c" },
  { docId := "administrative-licensing-law-2003", number := 29, suffix := "", textHash := "f4fbef55b2a61101f91a3694f3017cd83b17040256170f1f775c6b5b4c57390c" },
  { docId := "administrative-licensing-law-2003", number := 30, suffix := "", textHash := "e316d6f1e03e5bbcca8d9a7b1fb95e0b7b51b242c5db63f1aaeebfecc05a8a37" },
  { docId := "administrative-licensing-law-2003", number := 31, suffix := "", textHash := "463849f5884c70d7702f9a51970408c6e6019a5df09212396ecd08cc2d2700c4" },
  { docId := "administrative-licensing-law-2003", number := 32, suffix := "", textHash := "53467c3b1bb6c126623f9b348e4c260c1a9add57fc20c7e4c567bb6ccc8e3ffc" },
  { docId := "administrative-licensing-law-2003", number := 33, suffix := "", textHash := "021d0ee2910526b907a616cfbdb6448431571afe390dfa891813e9e25dd6e421" },
  { docId := "administrative-licensing-law-2003", number := 34, suffix := "", textHash := "e3e4031694011fa93b87250fd608995aa7fc10bc0ad55453c85b9e6c58a306ad" },
  { docId := "administrative-licensing-law-2003", number := 35, suffix := "", textHash := "f23b735766b14d6bdb3cfe892b113db0887d3dac2a34274968a9b3ee01ba5b85" },
  { docId := "administrative-licensing-law-2003", number := 36, suffix := "", textHash := "9560d02f0c65d71b4648bdf33f751736f40a136c2172cd71efe25b59f5e38f73" },
  { docId := "administrative-licensing-law-2003", number := 37, suffix := "", textHash := "e128ca81f7b03940c55a57d385074e7052f8b50c8656aede5356812e172e57fa" },
  { docId := "administrative-licensing-law-2003", number := 38, suffix := "", textHash := "f9fc1ba43dbe4888db7f3015aa51262e408610ce817abdc52835c0a6ff62c8b6" },
  { docId := "administrative-licensing-law-2003", number := 39, suffix := "", textHash := "cab03a017e00fbed9b53e18e1a897ff8d73ff3aed7cea9441141651b1c1c94dd" },
  { docId := "administrative-licensing-law-2003", number := 40, suffix := "", textHash := "f043d80fbe06cab111f20833b80d630909fd69981470a4ed59db764e7ab8a788" },
  { docId := "administrative-licensing-law-2003", number := 41, suffix := "", textHash := "78942deecec4923cb8e4276940f2122dba6ccfafa32fcef10dd0b73072979623" },
  { docId := "administrative-licensing-law-2003", number := 42, suffix := "", textHash := "cc70bc23c37469e52b87cfd765aac0c6ec7d24d4df04413b5f87d53fb6fd1ef5" },
  { docId := "administrative-licensing-law-2003", number := 43, suffix := "", textHash := "b03edf173b2a8c72f64940c9bcad7e288cdbfc9751b7dc4f3f78dee489234cae" },
  { docId := "administrative-licensing-law-2003", number := 44, suffix := "", textHash := "f4816986d6502eb47a5a99d2267015d251114b9a2f6ed0dadc1b51c79c873bbb" },
  { docId := "administrative-licensing-law-2003", number := 45, suffix := "", textHash := "8e9c2952f47177f2f0327133338d840726c4b510b4b8502b9a53580d423d526c" },
  { docId := "administrative-licensing-law-2003", number := 46, suffix := "", textHash := "09526f76fd873d646c8d0cfaf8105c60e4c284fd54e311c3284c135a37a60bd5" },
  { docId := "administrative-licensing-law-2003", number := 47, suffix := "", textHash := "c233aab3cf52d7bb21b9277aaaa75fd56da112633db0121e6ff1cd32fbe4a2c6" },
  { docId := "administrative-licensing-law-2003", number := 48, suffix := "", textHash := "66e56789b9d17b908a2400feb96df7c474d67fbda6627d63ea61a503c2db7f16" },
  { docId := "administrative-licensing-law-2003", number := 49, suffix := "", textHash := "c049683b310c480372e892bbdf18a603af590078342cbb24124d6964be3bb2e5" },
  { docId := "administrative-licensing-law-2003", number := 50, suffix := "", textHash := "90a317452987fc4fcc6ba80417b1a13abae17b44c717f77d665a66a0fb1dbc49" },
  { docId := "administrative-licensing-law-2003", number := 51, suffix := "", textHash := "240504e7304bd68221b62c20daface4efd52321553d295966431f8d30de347db" },
  { docId := "administrative-licensing-law-2003", number := 52, suffix := "", textHash := "9a2e19cddd692a8933d255ea9cd6fc6cc6f08c8143579072a6cb51891b2bc9af" },
  { docId := "administrative-licensing-law-2003", number := 53, suffix := "", textHash := "1b25495369869d5a0e0a0e2629e2726ab72e5328e36c93ddba6c76d1685ee557" },
  { docId := "administrative-licensing-law-2003", number := 54, suffix := "", textHash := "34801c59d34b3c31d9df82218e52bfea2da02de64f3c6b23ce85387215db6b3c" },
  { docId := "administrative-licensing-law-2003", number := 55, suffix := "", textHash := "35e1444405ec58c111a66ee9bcf6bd4e6365a7fd39e5e539e101fe292be6fcec" },
  { docId := "administrative-licensing-law-2003", number := 56, suffix := "", textHash := "6c4197d4957918afeb77bd5795de7a22d9f164f500d168905906af33b93e949c" },
  { docId := "administrative-licensing-law-2003", number := 57, suffix := "", textHash := "317f0886df4b22a025b2ae038424a63b903ea61dacaa798812c22b93f079dd9d" },
  { docId := "administrative-licensing-law-2003", number := 58, suffix := "", textHash := "337d7c835fd3660fe4b2b74f41907c2a72f6055bd7472302f619cddcbef96149" },
  { docId := "administrative-licensing-law-2003", number := 59, suffix := "", textHash := "edbb95581ca58c0ebb9a7c795070186f0041488a4c3bbffd0b6c9b85931ef9f3" },
  { docId := "administrative-licensing-law-2003", number := 60, suffix := "", textHash := "5543c59a3af3758e2a7cac6395f6507a35b054b0f604426da5c661429f0ad0b3" },
  { docId := "administrative-licensing-law-2003", number := 61, suffix := "", textHash := "e77c729cdfbd8a7d308d4308bcfd59b120a3d8c9adcb9054c03ef732332aa9ae" },
  { docId := "administrative-licensing-law-2003", number := 62, suffix := "", textHash := "43fcf4dd3bc71338a8cebca9101a02da9c1c7c5fe24a63d742621a73a56b2f2b" },
  { docId := "administrative-licensing-law-2003", number := 63, suffix := "", textHash := "9e1a68d6b9818a64667e01d6c0f980aeff2abb8a58ad6bcae88547216dd409f3" },
  { docId := "administrative-licensing-law-2003", number := 64, suffix := "", textHash := "a71afd0a740d202da588cdec7ab68db6a595ba42eeb404f62d2f31aeda72d466" },
  { docId := "administrative-licensing-law-2003", number := 65, suffix := "", textHash := "462e266557ba894ed12e0a21db21cdae6cc6a3b8032636c2c9fa4163a5c93917" },
  { docId := "administrative-licensing-law-2003", number := 66, suffix := "", textHash := "48387c4f2f6f694232629a97fb2c6170c85f6fee10f1023e26ab680e6d13bd0f" },
  { docId := "administrative-licensing-law-2003", number := 67, suffix := "", textHash := "eeabff79f0e9ca5affbfc99d31acdce14a92b6d98a1f212af3190cad0990bd77" },
  { docId := "administrative-licensing-law-2003", number := 68, suffix := "", textHash := "380f9d5813089dc0a7f4daf2cafc2d74a901918e0c3629ed8adaed078fd9a42f" },
  { docId := "administrative-licensing-law-2003", number := 69, suffix := "", textHash := "84660b948274001f19febaf8c4409c222a8147c7f2e1728653a39b642e220163" },
  { docId := "administrative-licensing-law-2003", number := 70, suffix := "", textHash := "89b7e7fa1f4b5147d63856aa50b8eedc80ce13362ec84fb63dbdcf051c58185a" },
  { docId := "administrative-licensing-law-2003", number := 71, suffix := "", textHash := "92434f32120cbfca5e6abbd02de3be926978c232f1d856bd1509f979562d1858" },
  { docId := "administrative-licensing-law-2003", number := 72, suffix := "", textHash := "2de696d0b6c0634e7216d255930f5c33ed8e8e78cfbd921ebf0454f047ccbe62" },
  { docId := "administrative-licensing-law-2003", number := 73, suffix := "", textHash := "a1b4f390eb0931e90b83c280b402659e131ad0ee1a75154f10873697c6ab8738" },
  { docId := "administrative-licensing-law-2003", number := 74, suffix := "", textHash := "bb1d1be683e70b7f4cfc081f408f33e0a1dab555f958834d652aad46e4ef4667" },
  { docId := "administrative-licensing-law-2003", number := 75, suffix := "", textHash := "e637f5939ebd6c0bd64b6e0ccc8b3617b25d1a5cd2bfd50fcad4fd2909a9acb1" },
  { docId := "administrative-licensing-law-2003", number := 76, suffix := "", textHash := "47179e0e440383042c0f633b5505b86c891daebcec3eaf0e94a46eee8e515d5c" },
  { docId := "administrative-licensing-law-2003", number := 77, suffix := "", textHash := "81a69f9c78fd86b28c46cd9390e6a309ccc5eb871fd057ff050f4c651db536ed" },
  { docId := "administrative-licensing-law-2003", number := 78, suffix := "", textHash := "c4ac165680b566c778cd72fa772e88c4494c799d2cbf81d5b11959500e88bb20" },
  { docId := "administrative-licensing-law-2003", number := 79, suffix := "", textHash := "bb038e2ad01ca2486130141e8944e354721f6f5082940d1a38a3c51cd6ca1d51" },
  { docId := "administrative-licensing-law-2003", number := 80, suffix := "", textHash := "43e075307a71614b9ab8e93d0579a2680c9fe02b53a44e8086224b26935cba56" },
  { docId := "administrative-licensing-law-2003", number := 81, suffix := "", textHash := "158ed36ace5a23785ad3f422d1b1bf4ac95a500b656758fac03ec23fca5e005b" },
  { docId := "administrative-licensing-law-2003", number := 82, suffix := "", textHash := "cd3680625b130a1535bc51361f7f7d7ada0f6a2d6e3907a0a06126ae190936eb" },
  { docId := "administrative-licensing-law-2003", number := 83, suffix := "", textHash := "dbc03b9e4e893193edae406a659a5234da9e394477f86383cb9bc2a1ce45a2d1" },
]

def references : List Reference := [
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 13, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 14, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 15, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 17, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 14, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 17, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 15, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 20, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 13, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 21, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 13, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 42, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 26, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 53, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 54, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 55, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 56, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 12, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 56, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 34, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-licensing-law-2003", sourceArticle := 71, sourceSuffix := "", targetDoc := "administrative-licensing-law-2003", targetArticle := 17, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 83 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.AdministrativeLicensingLaw2003
