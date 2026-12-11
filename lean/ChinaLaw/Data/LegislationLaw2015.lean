import ChinaLaw.Basic
import ChinaLaw.Data.Constitution1982

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.LegislationLaw2015
open ChinaLaw

def document : Document := { id := "legislation-law-2015", family := "legislation-law", version := "2015", published := 20150315, effective := some 20150315, articleCount := 105, sourceHash := "96edbf2c0ac15d55ea9b33911d3da4ba653691366277c1a50d18e1a67d9f3cc9", subarticles := [] }

def articles : List Article := [
  { docId := "legislation-law-2015", number := 1, suffix := "", textHash := "135415a5b4f9adf12a969db4570f76f046fecb82e4e4800104ac057558810551" },
  { docId := "legislation-law-2015", number := 2, suffix := "", textHash := "a1b689e583bafbf95a880ec31a7df6cb18315ff7471f412558dc13e545f1a366" },
  { docId := "legislation-law-2015", number := 3, suffix := "", textHash := "a0bc34f129d67b25dd932a97744bd297a34647eb74cd3d84d7d3d608724343cd" },
  { docId := "legislation-law-2015", number := 4, suffix := "", textHash := "e80822653edfe855f2d2a30af43cdbd4278d87d46b0e70021bcf2c5b157856b1" },
  { docId := "legislation-law-2015", number := 5, suffix := "", textHash := "396eec386d5aaa30c2dd2fd8ac1e4d797ccd566fa35e9b22bcc7a0110693e8c0" },
  { docId := "legislation-law-2015", number := 6, suffix := "", textHash := "53e428ef54c0900ce7041616aeb723607f63638e60f9a297246b44af87d431d9" },
  { docId := "legislation-law-2015", number := 7, suffix := "", textHash := "dfac34329612c4cd9dd8546dea38e3c9ec3774675a45a18758a2e618aae6c83f" },
  { docId := "legislation-law-2015", number := 8, suffix := "", textHash := "e0d13b09d9384d67ae24839f3f297b97633c6028ca6f1d60e8ef56b7bc85d838" },
  { docId := "legislation-law-2015", number := 9, suffix := "", textHash := "fbcaf979697222583f42599849ab96cb6319b102c5f5ddb3e17675baa4cb178d" },
  { docId := "legislation-law-2015", number := 10, suffix := "", textHash := "82ac43c527f9c2d3460f8c788de66931eb83a1f061cc87b5ecf5cf0785c7d2f0" },
  { docId := "legislation-law-2015", number := 11, suffix := "", textHash := "5be81e8f711aa305aa03afec855c4783e2edd057a17d5d376417a3e58069c47b" },
  { docId := "legislation-law-2015", number := 12, suffix := "", textHash := "2d88ce70706ab6f5787629b14f5c09eca3e62b8367a59d5dcbb22a80a1d8338f" },
  { docId := "legislation-law-2015", number := 13, suffix := "", textHash := "d1a039e1e61024bda9c803ac13ae3ae65e85eb35366e071f66cb63790d30cea6" },
  { docId := "legislation-law-2015", number := 14, suffix := "", textHash := "10d75ca09b963982f773dc1933f518bc69268e191d56e03bbd02fc5d1fb06e2a" },
  { docId := "legislation-law-2015", number := 15, suffix := "", textHash := "248230ae08c135594dea2f41feb57549e681d1c510b6a93bb3dfbcf5e44551bb" },
  { docId := "legislation-law-2015", number := 16, suffix := "", textHash := "0ed29bf778931a5af96dc1a1e5bf99b7c0df934ccd942fa2cf55b788fd99ceba" },
  { docId := "legislation-law-2015", number := 17, suffix := "", textHash := "cd50946df85d91e956cb21aa36dc0b70c0f281590954e549a18ce012bbb4bbd7" },
  { docId := "legislation-law-2015", number := 18, suffix := "", textHash := "0ce5da8aa9ced0d5d8cee79f490951b431bd57d891265e6b12ee6b945375e79f" },
  { docId := "legislation-law-2015", number := 19, suffix := "", textHash := "6f9d21dde3f2726857cd73bf5cf6808488911bd8acda4b45d82b83e5d7415510" },
  { docId := "legislation-law-2015", number := 20, suffix := "", textHash := "801f5ef3744f904fba1b719ba224c75bf7df06381f58ea2f3e0c2ae54164a27a" },
  { docId := "legislation-law-2015", number := 21, suffix := "", textHash := "97ff0ab5ee69bf8798cbc7d52347e1deff9e25ea5817798050e32aee99ec483d" },
  { docId := "legislation-law-2015", number := 22, suffix := "", textHash := "913fcd0b11fc9d99dd1f18932c90836d445187ffa41ee9ed45b05f5fd58d2fcc" },
  { docId := "legislation-law-2015", number := 23, suffix := "", textHash := "655b7a79d746b71ddf3f7670aafbdecd8d9ff327352af49052fa8e26ef2c3d9a" },
  { docId := "legislation-law-2015", number := 24, suffix := "", textHash := "2a72ed80afb99b2f5bd7d8e27daeb974cf22d9aa60eddfeb6f230ce5f13bcbf0" },
  { docId := "legislation-law-2015", number := 25, suffix := "", textHash := "f354ffbf341c11a9b5ce9e153059d2b5336a835e7d090eff59f3ec2b3f1a07ca" },
  { docId := "legislation-law-2015", number := 26, suffix := "", textHash := "e5c2bf4287131b0975c733d3726e7602fc3f1316adcb53527306b383df3ec01f" },
  { docId := "legislation-law-2015", number := 27, suffix := "", textHash := "fb025d7e5c15d200150e1ee2fb075e76d5e9c65ce22c08d8fb046c58c3e3a381" },
  { docId := "legislation-law-2015", number := 28, suffix := "", textHash := "74d9087a6ffff800a7d614bda9ed8447d18cbd65fa3e9042dbd015edb6f8d1e6" },
  { docId := "legislation-law-2015", number := 29, suffix := "", textHash := "5be6e0ca8057b80b00383804644667b1c730f390875e18055c6c79557ed358fe" },
  { docId := "legislation-law-2015", number := 30, suffix := "", textHash := "cf27af016d023745416cbf95e8d2531af73c025cd5a400107cd1415b32d37b1a" },
  { docId := "legislation-law-2015", number := 31, suffix := "", textHash := "ecb6ea2f7112911c2043ee9ccebe0731606c9da2c6bc63279e7efdae9ccc63f4" },
  { docId := "legislation-law-2015", number := 32, suffix := "", textHash := "391c5358651cb840f08d9298eb24955959b109bd63bfdfaad3841f15ef64df11" },
  { docId := "legislation-law-2015", number := 33, suffix := "", textHash := "93d6a886573e02932ab08523128d0ac0deb94ffc9c6e467cff6fab5869cdd4ff" },
  { docId := "legislation-law-2015", number := 34, suffix := "", textHash := "805dc03f7076676fde77a50137f5eed4a98d0f80d49d5184ca827279d2e5b4b6" },
  { docId := "legislation-law-2015", number := 35, suffix := "", textHash := "2911bd226b75f74f012c092c98e5b0f644076c574bc2e6daeb24f61160bcd4c8" },
  { docId := "legislation-law-2015", number := 36, suffix := "", textHash := "51a212812141c53129a4bc2843d0a4f83a0a1a16761c7a861cfec15b4f1b8994" },
  { docId := "legislation-law-2015", number := 37, suffix := "", textHash := "f43f5746099f2fd8feaafab860bbf574cf8330bc63d5129f17cee4432de0202d" },
  { docId := "legislation-law-2015", number := 38, suffix := "", textHash := "16ff04d48182f9ea5d2ae3bc2cdec71a7d1aa3d81cc996cf87450319bc5733e7" },
  { docId := "legislation-law-2015", number := 39, suffix := "", textHash := "d8fd19950b123e836765dbcc2c7d1cfb7d5974b8746f14332e7dd8127163e537" },
  { docId := "legislation-law-2015", number := 40, suffix := "", textHash := "bb664ebd1058f37aa881e50aa9a9c7da7e4027d235c77fcb24a4e67d412fd5c1" },
  { docId := "legislation-law-2015", number := 41, suffix := "", textHash := "e5b9daa62af1eb69c6426cd6e99de1df89da46d32e4e1373408502a81520596f" },
  { docId := "legislation-law-2015", number := 42, suffix := "", textHash := "c37241b3b63e81f24030f41e1cca427198e125f91f533f83eeb8ef53369305b3" },
  { docId := "legislation-law-2015", number := 43, suffix := "", textHash := "789b0e421d480d688ed692ee4ceba5ea1a16bfa214352c31eda7caa13b42a4ce" },
  { docId := "legislation-law-2015", number := 44, suffix := "", textHash := "f7a13698003280128c19bf596262586e564fb1cace4946f08014a06e512edc98" },
  { docId := "legislation-law-2015", number := 45, suffix := "", textHash := "0ced182a2a610387d2347a69ee6a466995286bcec205aa240e8039ba4a12e87d" },
  { docId := "legislation-law-2015", number := 46, suffix := "", textHash := "0d830497a4e3e4005ed8c9ef974c205be06039e1a0119b02b3e79819212ab1ee" },
  { docId := "legislation-law-2015", number := 47, suffix := "", textHash := "adba0ceffb5a42f42fa7810b8d136a214523b39883386476cbf735f9a02812f3" },
  { docId := "legislation-law-2015", number := 48, suffix := "", textHash := "7d0baa54aaa66f1780b0ce8aa028f05ed5d06e07fc764151dc35ccc32532d032" },
  { docId := "legislation-law-2015", number := 49, suffix := "", textHash := "d329a15b6d5483620a9fa2f668ae1dec4964bfdb3f0d674e4736ad37ea307215" },
  { docId := "legislation-law-2015", number := 50, suffix := "", textHash := "e2a03edd52e2628b795ae7ffbf6362817edf1bcf567e0b5b933ea079258d6223" },
  { docId := "legislation-law-2015", number := 51, suffix := "", textHash := "8d9d39f91b3af02a701d1b7be76485effb4d0d96fcf12ee21d259fe66a44eeb4" },
  { docId := "legislation-law-2015", number := 52, suffix := "", textHash := "17b6c4dcb21f18774aadbe6d07958aa25c0d8751bceb18b93fb8c0fb84e3e00a" },
  { docId := "legislation-law-2015", number := 53, suffix := "", textHash := "996e1441126aa022c2925c907d1a88c6ce04ceb1990bca4d646c3116c271a22b" },
  { docId := "legislation-law-2015", number := 54, suffix := "", textHash := "dcdc58024a1694a53c5473cbf856a329dcf469faae584ce4ec6cc86d158c85b7" },
  { docId := "legislation-law-2015", number := 55, suffix := "", textHash := "ea64085cb2fe3b0c7d6526809006ac4e01522d90a0264d646715f6cd2d3fa01f" },
  { docId := "legislation-law-2015", number := 56, suffix := "", textHash := "be2b31b6d12a2044cfdebc6e2a8018ee6e7c057107b0a910dc109ac5e5b1254e" },
  { docId := "legislation-law-2015", number := 57, suffix := "", textHash := "2415b899a53f3014b500efe1d8277fa009fd9ecdd98b1ab0f0a00bd3cf7cc23a" },
  { docId := "legislation-law-2015", number := 58, suffix := "", textHash := "a563124861a8817c704d87bc12c2d1245c272d9ab8f040e40af9c7a12a2b4adb" },
  { docId := "legislation-law-2015", number := 59, suffix := "", textHash := "0ddc95941f6178e10968e95e2686fd6c414f3a876a6a99b564c93d88b7fe2629" },
  { docId := "legislation-law-2015", number := 60, suffix := "", textHash := "0d14199842ccfdcd37866494ef2249cd42ccb6895f85fed918adb6c4673c5175" },
  { docId := "legislation-law-2015", number := 61, suffix := "", textHash := "4192aa657acf113114e175499595052bd638e75c1ae3a483cd91418d8ad69cb7" },
  { docId := "legislation-law-2015", number := 62, suffix := "", textHash := "6d255384aaa406fcb349c3cd459409e8d01b0758cfd91fa024e104c39208bff7" },
  { docId := "legislation-law-2015", number := 63, suffix := "", textHash := "36c0cbefd97061ecd92bfbe76b52ddf184b420b2bcebf17fb8ae863bd874e4b6" },
  { docId := "legislation-law-2015", number := 64, suffix := "", textHash := "20fca21377919fb314c0b34a6579e18922d6c3694992c479e1dc1b569d1ee8d4" },
  { docId := "legislation-law-2015", number := 65, suffix := "", textHash := "a8f25ea7da7956a922670f278cb7bd21b9fdb040514bdaf79bf0c61e898da07c" },
  { docId := "legislation-law-2015", number := 66, suffix := "", textHash := "1bffeb912d4718f25d4980d02988bfa512c94086e3c3b5c161b388203817aa97" },
  { docId := "legislation-law-2015", number := 67, suffix := "", textHash := "06b65410202f5c0bcecec42434c750398fe905c93b153a8266f844beed57472f" },
  { docId := "legislation-law-2015", number := 68, suffix := "", textHash := "0bb31c2196ac0aed8bfc19e6d565c486bb03a7d2a783a817a53aef71c9dd872e" },
  { docId := "legislation-law-2015", number := 69, suffix := "", textHash := "23e06ff04fe65a89aa6d1b8645549dbe567a1b2d4d3ca295d2788fde38a706af" },
  { docId := "legislation-law-2015", number := 70, suffix := "", textHash := "390aed5a9e4224d8c3b6e00e0a9affff53b3e6659577bb36cdb97861b60523d1" },
  { docId := "legislation-law-2015", number := 71, suffix := "", textHash := "074780e2fdf020d42eb2caeefc51b87560b4d11d3f66b017ab7d53d56750d44f" },
  { docId := "legislation-law-2015", number := 72, suffix := "", textHash := "0c2c55f719cfab74a15e9d96a69c7564cd91c0e565c834d189b9dacf9791f0a5" },
  { docId := "legislation-law-2015", number := 73, suffix := "", textHash := "ea123ffcd6b1f5250e795203ade3a071ef0eecc5b8c3d881b3641e0da255b88d" },
  { docId := "legislation-law-2015", number := 74, suffix := "", textHash := "313740e7d6c5ba7c0bb47af62a4650b18eb95658cb18946532973433e5ab8d98" },
  { docId := "legislation-law-2015", number := 75, suffix := "", textHash := "d5d6106402ca434cf4eef0cc944af0d1a56728983a4c03e85946a8c0f4a07f66" },
  { docId := "legislation-law-2015", number := 76, suffix := "", textHash := "264f7cf98ffe63c4bb1ee8085abfb63e98d3084840adde3772e74b02809f75d2" },
  { docId := "legislation-law-2015", number := 77, suffix := "", textHash := "5aef9bb91ef1fbfdbcf2477c0f636476083abd9a0c1bd7bfa1e76bb072198d66" },
  { docId := "legislation-law-2015", number := 78, suffix := "", textHash := "ff45b40a454a5283cbf6d8d7d644780aa408a09c6eefc2ab6c1d25a8dd473354" },
  { docId := "legislation-law-2015", number := 79, suffix := "", textHash := "555b697c06d6853c24d8afd84e969bbbe0606006b8326d85c1a9be8617545fb9" },
  { docId := "legislation-law-2015", number := 80, suffix := "", textHash := "6e1aa64e6300afa62ab01e72423bce2765610e200de08e3d2436886a114a3566" },
  { docId := "legislation-law-2015", number := 81, suffix := "", textHash := "8c2e28617a763f54c7974365975f2ba354d8427496a4247ea483b04cb8502aae" },
  { docId := "legislation-law-2015", number := 82, suffix := "", textHash := "07c9fc23a36a3ff5082a218dc8aa2c2cf46ef18348ba3677f46ec6109da35faa" },
  { docId := "legislation-law-2015", number := 83, suffix := "", textHash := "e584747f3d9464deda2271b4140d34a247c8565b8486a555d65a7e2604028f95" },
  { docId := "legislation-law-2015", number := 84, suffix := "", textHash := "fd0756e18aa623e13633f30a9ae3ffbd43a9be337c30d3b34ec08d6252e04d1a" },
  { docId := "legislation-law-2015", number := 85, suffix := "", textHash := "8ae41923a05513c5edd03b1b6f51c0c553a1fd99437cc1b80b07d27a5039fd80" },
  { docId := "legislation-law-2015", number := 86, suffix := "", textHash := "a6f4645d61738234ccaaf4b0cb9869a18b64a2012b5bfe5319abe00ca8d40a58" },
  { docId := "legislation-law-2015", number := 87, suffix := "", textHash := "499319dc46d5fe8fc446790c09f38aae95b4806f3a4d54d603c2f8d5acef0a6e" },
  { docId := "legislation-law-2015", number := 88, suffix := "", textHash := "caff0238391b8a28a5fa102e114a082882da92130336c53d563203c8c2d29b42" },
  { docId := "legislation-law-2015", number := 89, suffix := "", textHash := "3065f0d7048c147b50387eef031aeb587394db330aa8a99b5e5e9c75330ec784" },
  { docId := "legislation-law-2015", number := 90, suffix := "", textHash := "13657ced5d988e588be4c534755955e31685785f4a8d35218b54f74e86d15a0f" },
  { docId := "legislation-law-2015", number := 91, suffix := "", textHash := "8fbdfd9d62e7823bcd866924aac949dd1a6a0b8a90f0544ae45806509dd39b79" },
  { docId := "legislation-law-2015", number := 92, suffix := "", textHash := "1e886f135b40da4cd35f85bef23381d757d5e7be386be570e84e5fffa5480819" },
  { docId := "legislation-law-2015", number := 93, suffix := "", textHash := "1c1c3209f15602afdadc1f76bc28a9ebc70eed4a4d5f51dacc6090fa1e6245c4" },
  { docId := "legislation-law-2015", number := 94, suffix := "", textHash := "0d4321c7770482b0a051e14c2fb4d94bcd97caa1a64b46dd2cb9ccc068b58139" },
  { docId := "legislation-law-2015", number := 95, suffix := "", textHash := "c0990591781b0be60f72153e7ac0ef6cc9d6eb8693fdee0c39be369d6cd4ea52" },
  { docId := "legislation-law-2015", number := 96, suffix := "", textHash := "8ce4e0b29d7485009e7266b3204e8ddb6933fdc6d3db101c497302beb22cbf01" },
  { docId := "legislation-law-2015", number := 97, suffix := "", textHash := "02928b9286182d964fa4219e7f2033df5fe891492dc3d0a8e09cecf45bd620da" },
  { docId := "legislation-law-2015", number := 98, suffix := "", textHash := "1c9f34b3b556729ba62b1caccb44a657cf449469f96533237924868f696875bb" },
  { docId := "legislation-law-2015", number := 99, suffix := "", textHash := "43a0d508b0f55e2d12bd3a934254e42a2e2e9df9db5a7cf2f88e414197bc0565" },
  { docId := "legislation-law-2015", number := 100, suffix := "", textHash := "7ff8a2032743ca58422892cc6a0c2ff902905c354b3abef4e23f88d37ef52e0a" },
  { docId := "legislation-law-2015", number := 101, suffix := "", textHash := "d9c4ecfaceee5032e21c33552ce2891b624cc2a7867221533f85b632323cff4c" },
  { docId := "legislation-law-2015", number := 102, suffix := "", textHash := "938388390245e92f3f6dd7dcc69cbd6f8f64cbe58ce0dc45a934b9161705a836" },
  { docId := "legislation-law-2015", number := 103, suffix := "", textHash := "afa2c3f287412b9f7d8f95b0e373ca80c78ecb5b2974a807ac6db5a5c8e1f760" },
  { docId := "legislation-law-2015", number := 104, suffix := "", textHash := "f0ca51f2f75a5e35b37a4bb6a441160a0f641b88f958df34b3d7a9a29e7b79ab" },
  { docId := "legislation-law-2015", number := 105, suffix := "", textHash := "15b8476b35c3ff329a1e993d0442c002715ec49f7d49e255dc06bb2498de4a55" },
]

def references : List Reference := [
  { sourceDoc := "legislation-law-2015", sourceArticle := 9, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 8, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 65, sourceSuffix := "", targetDoc := "constitution-1982", targetArticle := 89, targetSuffix := "", kind := "cross_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 73, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 8, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 73, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 72, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 96, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 97, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 97, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 75, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2015", sourceArticle := 104, sourceSuffix := "", targetDoc := "legislation-law-2015", targetArticle := 45, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document, ChinaLaw.Data.Constitution1982.document]

theorem article_count : articles.length = 105 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.LegislationLaw2015
