import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.AdministrativePunishmentLaw2021
open ChinaLaw

def document : Document := { id := "administrative-punishment-law-2021", family := "administrative-punishment-law", version := "2021", published := 20210122, effective := some 20210715, articleCount := 86, sourceHash := "bb7696e614c35b21a6d4f9c962027fbe652ceae9d39b5104c3f07f254f444c68", subarticles := [] }

def articles : List Article := [
  { docId := "administrative-punishment-law-2021", number := 1, suffix := "", textHash := "4fa7e9a07434cdbb9a010ce575b0b270a2d7030ff4df531a8a993f62291f2679" },
  { docId := "administrative-punishment-law-2021", number := 2, suffix := "", textHash := "89bd83b8a518a052b366ef8739452da02828ca51c232c2624d305df5091d8e16" },
  { docId := "administrative-punishment-law-2021", number := 3, suffix := "", textHash := "44ec8dd90c6498bb936b51f12109817da8be54878b66d8518ebbba24b35fc29f" },
  { docId := "administrative-punishment-law-2021", number := 4, suffix := "", textHash := "7f0b10671e2babf0a4274fa3b45b11a3b25137cd213fb578cf06168e22b2b458" },
  { docId := "administrative-punishment-law-2021", number := 5, suffix := "", textHash := "946040e0bbaf13317ff68c8f6d5865f5c671b3a2793a8cac50c0e2986d0efdf6" },
  { docId := "administrative-punishment-law-2021", number := 6, suffix := "", textHash := "ce7fe022a81f4b3e5cb0c41ddad10300765775fc976817a37a61293dd388cc43" },
  { docId := "administrative-punishment-law-2021", number := 7, suffix := "", textHash := "e6f4e4d58c25bee6eb3bb30c64063e29beef150c1d4cc10b42afb4307d0ac483" },
  { docId := "administrative-punishment-law-2021", number := 8, suffix := "", textHash := "2988ccaba58ab75852b7bbf2231d90ffb1d9a17bd4066f59420ca06e97ad4954" },
  { docId := "administrative-punishment-law-2021", number := 9, suffix := "", textHash := "bc3700fae68d4da443f25820d86948133236bfadb88d64b43f0fc008faaa654c" },
  { docId := "administrative-punishment-law-2021", number := 10, suffix := "", textHash := "d0673668476a8d38b6e0b5e8d26fe4f8d6484b85fec6b2851460e94f80f8a613" },
  { docId := "administrative-punishment-law-2021", number := 11, suffix := "", textHash := "c68815b645cc5e4955d069e824acc29b187dad48818ebf0b407971c2a958031c" },
  { docId := "administrative-punishment-law-2021", number := 12, suffix := "", textHash := "6a396f7d5641afebab3b41014806b59d005a2ff2bc3dbce97668d0304098d03d" },
  { docId := "administrative-punishment-law-2021", number := 13, suffix := "", textHash := "eeb61468334105fa562b678fb0e8c539934bf94b88cbf6ecbd363f18c0a8a196" },
  { docId := "administrative-punishment-law-2021", number := 14, suffix := "", textHash := "46e64e3739fc7945cef62a0b1649210554679453a44b4e8faf7962895bed578a" },
  { docId := "administrative-punishment-law-2021", number := 15, suffix := "", textHash := "b488e01593f1bcdc4b309678d4638550415029eb547528a23407049c32807659" },
  { docId := "administrative-punishment-law-2021", number := 16, suffix := "", textHash := "a806471eb85f8d0940d908f84673e2bbe100640c91e200c4b0aeb2cf24639dd6" },
  { docId := "administrative-punishment-law-2021", number := 17, suffix := "", textHash := "a1b02c8f10e52421afedab95fd9b6fac7ed30e68b13966cff0883807e01c576b" },
  { docId := "administrative-punishment-law-2021", number := 18, suffix := "", textHash := "f4ba1d9dd0d345be769880ed4387e90adc53ab408f056ac53a5c6fee3e713caf" },
  { docId := "administrative-punishment-law-2021", number := 19, suffix := "", textHash := "413c86ba8c805028eaa4604cd3b0020f2f4eed1062d1a03659e52419a05a7bd9" },
  { docId := "administrative-punishment-law-2021", number := 20, suffix := "", textHash := "0cb63f2b5dcc8960d4b801614a7ee3837c3c6d62732ce523de8e3cd0a504f6cb" },
  { docId := "administrative-punishment-law-2021", number := 21, suffix := "", textHash := "251050070bd073cdb9a3c76e0b3d20702e5d9fa8d5be39db04c9632fddae6492" },
  { docId := "administrative-punishment-law-2021", number := 22, suffix := "", textHash := "c9d1b6679de73e91025c6d60443103b4be75f44e2c0354d741769aa72770be56" },
  { docId := "administrative-punishment-law-2021", number := 23, suffix := "", textHash := "1cd10cac2adf3a764ae8e81b6d84e9dbd39ad9fe890405ad3e30c8de09d7b5f0" },
  { docId := "administrative-punishment-law-2021", number := 24, suffix := "", textHash := "0e677a93ff16e8b8c820184bfd0d1c8fa0b8f273e7efd64236d2583104dc6b73" },
  { docId := "administrative-punishment-law-2021", number := 25, suffix := "", textHash := "3245785967c20982ddeac15c10c195cad34a371b91855fe388a5f4c018801272" },
  { docId := "administrative-punishment-law-2021", number := 26, suffix := "", textHash := "b7d911f318c2e0a1e1a8357c9a082288cf4d02f134cadb0703a37aa4162e0fc8" },
  { docId := "administrative-punishment-law-2021", number := 27, suffix := "", textHash := "9f4cf9d9b60e8015f3ff04f4b8ad232134cbc7d27ad0ced064fd74d6a1c90cd3" },
  { docId := "administrative-punishment-law-2021", number := 28, suffix := "", textHash := "2b77cbd846684fa55304cc93c95f9a3c0f5dcc26852b60e27b0e0a9240ef96f4" },
  { docId := "administrative-punishment-law-2021", number := 29, suffix := "", textHash := "afcf944e944e15e9911de16d8b7173554cec5b13369305f5af0514655c57fa2f" },
  { docId := "administrative-punishment-law-2021", number := 30, suffix := "", textHash := "600fa61185def7ec10256a770677304d710d1b0ddffe31be05af56d03f789b64" },
  { docId := "administrative-punishment-law-2021", number := 31, suffix := "", textHash := "1da790a7c9039373cfdcd0e5268fc0e41364a0df84b6f29b1709549e6823cb5d" },
  { docId := "administrative-punishment-law-2021", number := 32, suffix := "", textHash := "af28012bfa05aefc22792d22267c3280eb82081ea718751cf2a895b2d76e3041" },
  { docId := "administrative-punishment-law-2021", number := 33, suffix := "", textHash := "975cc55f02a888cd38d656439864ccc373c847f25a368aa4b4c3dd14032e8c24" },
  { docId := "administrative-punishment-law-2021", number := 34, suffix := "", textHash := "e1214003045b403a80c8ae6fac2551a656fc5b6146889a91977e7240a8fd0a91" },
  { docId := "administrative-punishment-law-2021", number := 35, suffix := "", textHash := "5342d46052da2db404dfc6b7dc5247ffba7ac5707f63c51af20df4c9fe4e7d0b" },
  { docId := "administrative-punishment-law-2021", number := 36, suffix := "", textHash := "beb6c0c713437320cd45c3f1c67000f1dcadce0da17d2013ed5779a083714475" },
  { docId := "administrative-punishment-law-2021", number := 37, suffix := "", textHash := "b09d78cceac94cadae49ae00577a3a73473680256d8c564249cbeee63ed9a148" },
  { docId := "administrative-punishment-law-2021", number := 38, suffix := "", textHash := "400747008a8baf6109e84baff7f08294c347e1e53bc14aa0c2684d2051e16b36" },
  { docId := "administrative-punishment-law-2021", number := 39, suffix := "", textHash := "9745127f64da5d17104f44757155e825e193522078ce6f1241d01372d576c9b5" },
  { docId := "administrative-punishment-law-2021", number := 40, suffix := "", textHash := "f6c208eb32e9f3811dcf16c69cc83d4144f09cb901b475476c629eb0b618cf2a" },
  { docId := "administrative-punishment-law-2021", number := 41, suffix := "", textHash := "faf5ee80cdef2a07cd09214625a498cab27b1d8c8085b9a664e12618aaed45b9" },
  { docId := "administrative-punishment-law-2021", number := 42, suffix := "", textHash := "07852ecec906755b874392074b23b72636972d8a29942e741c455c1ca348a92e" },
  { docId := "administrative-punishment-law-2021", number := 43, suffix := "", textHash := "d0398f3d5c977e65c6b86b918ca976839760fefcc2477f55b886f1645df9dd9f" },
  { docId := "administrative-punishment-law-2021", number := 44, suffix := "", textHash := "cc42e019f5dd1d1b36d3bbfe92e78d8426ecb2177df3a731e531b8e277f59117" },
  { docId := "administrative-punishment-law-2021", number := 45, suffix := "", textHash := "4be8e4e257be8d65e845b1ec75504cb88cae8c8e9543aebfce4fc85157e65cae" },
  { docId := "administrative-punishment-law-2021", number := 46, suffix := "", textHash := "b27494790245f66f945db49b69ca7bb16a13eaa86a1d2d56395ddb57ee47bcff" },
  { docId := "administrative-punishment-law-2021", number := 47, suffix := "", textHash := "643387b4a1fd45ad7dda1d98a53cd53d46a86480b08b2c02f58fbc282d4905a4" },
  { docId := "administrative-punishment-law-2021", number := 48, suffix := "", textHash := "ea0ec99565883aa21f308ea710cb79a9e6962071ba9d39d9c38cc8908466d0a4" },
  { docId := "administrative-punishment-law-2021", number := 49, suffix := "", textHash := "cc6f06078898f49a55f020b15c6bc87097351783c9ba83467d2b20452e07d9b5" },
  { docId := "administrative-punishment-law-2021", number := 50, suffix := "", textHash := "fd7acaeea5ca86fde25086d0d1a944db7151be9676b0d124d0b26623c32271a9" },
  { docId := "administrative-punishment-law-2021", number := 51, suffix := "", textHash := "2eaa940acf27fc136abea0da6753927e0eed9055343164604145a0d7ae8d3e98" },
  { docId := "administrative-punishment-law-2021", number := 52, suffix := "", textHash := "842330821e3b25e7295fb2cc51992314d1d213ef3c8d6c46329ddd99462cbd22" },
  { docId := "administrative-punishment-law-2021", number := 53, suffix := "", textHash := "4c3fea3d39c687d35b44c8ddc2722e2d70bcb8ff76265afefa68b6f4e4b77f36" },
  { docId := "administrative-punishment-law-2021", number := 54, suffix := "", textHash := "1e7a881f791e30a31c7b0c84182b8d36c61f32072bdbf1a831d85c67deb08bb6" },
  { docId := "administrative-punishment-law-2021", number := 55, suffix := "", textHash := "8311101dcb4e11859ad644e1a16665a362538177edbc1352f0881f5d111ea6c8" },
  { docId := "administrative-punishment-law-2021", number := 56, suffix := "", textHash := "72b12b52fa70ce4c7a93908e8c90b5b54622067a4ac64d96c8e9e3973e4798ea" },
  { docId := "administrative-punishment-law-2021", number := 57, suffix := "", textHash := "44a8c9edaac4724fe742df87f6f028ace61ed6fc3eccfe859d8a009d659a61cf" },
  { docId := "administrative-punishment-law-2021", number := 58, suffix := "", textHash := "fbaca869bb9af9f87f6f7bc806d5bcf0c9475870475fa31aee80573b5dc49702" },
  { docId := "administrative-punishment-law-2021", number := 59, suffix := "", textHash := "d284df0d8a905979130aefdc3067b74647ce3820f325c82ae4573e5e7491525b" },
  { docId := "administrative-punishment-law-2021", number := 60, suffix := "", textHash := "244f7eb224e02425af7a79aaf4c922fc804dec31164387eecc62599a20594006" },
  { docId := "administrative-punishment-law-2021", number := 61, suffix := "", textHash := "51ae5693808e209c52f4715544a8caede03fec9794ca2497f2ad34212e66170b" },
  { docId := "administrative-punishment-law-2021", number := 62, suffix := "", textHash := "e92f2d194f3a6f76c368c74da2e4fb9b0c30496f0fe605419e6f432cb242b6fd" },
  { docId := "administrative-punishment-law-2021", number := 63, suffix := "", textHash := "ccb03070a8a756ed40013d821266c37a4ed352cd3f2856adfe5d8f71f8346d21" },
  { docId := "administrative-punishment-law-2021", number := 64, suffix := "", textHash := "fb9ba53662ca6d6404c86d596280fbdde22c5542c5eb2ebe7d78b724daca193d" },
  { docId := "administrative-punishment-law-2021", number := 65, suffix := "", textHash := "9f4485f6d54b894583df981e98799474b805c7de2dacb18d965e134b2cdc1929" },
  { docId := "administrative-punishment-law-2021", number := 66, suffix := "", textHash := "d1260453b53b0e1fd197a7e84510ca414be718c3dd40d9cfc4320009f4a9139c" },
  { docId := "administrative-punishment-law-2021", number := 67, suffix := "", textHash := "fe33d106d081d6e58270afd90359431404181530e6e011615b23b486075aadfe" },
  { docId := "administrative-punishment-law-2021", number := 68, suffix := "", textHash := "211278906a43066751ad5b06a330f466130547d3f9f75d5070232035fb2a3eb8" },
  { docId := "administrative-punishment-law-2021", number := 69, suffix := "", textHash := "18eac85b6133cea4793c99931468f67e93fea28f940292d09980a0af2ace7c88" },
  { docId := "administrative-punishment-law-2021", number := 70, suffix := "", textHash := "577b896a0b0f846c0b1cd3e55adb032863fc58a25fe8306701b125598a384bfe" },
  { docId := "administrative-punishment-law-2021", number := 71, suffix := "", textHash := "a97044f0051973262470eb0ed7a0022f9df4439f0dbd7d29318c1d92c8d417d9" },
  { docId := "administrative-punishment-law-2021", number := 72, suffix := "", textHash := "b9c2cdf24e3dc72d9068f625c897c4c55e4e4976ee291e9ae235592b2612de2b" },
  { docId := "administrative-punishment-law-2021", number := 73, suffix := "", textHash := "299cecea11dbd624330c08e6822530cad94a91d8f2649ef6ccfdf1233ec812ab" },
  { docId := "administrative-punishment-law-2021", number := 74, suffix := "", textHash := "f9c15036828ef72e8ef7d27879ac59f22407a8186553b4c1fb90a2da553de129" },
  { docId := "administrative-punishment-law-2021", number := 75, suffix := "", textHash := "3933fe1f911d2b3c9590d0d88e99a5b7839927aa95c3659e9d9cc84639f61d68" },
  { docId := "administrative-punishment-law-2021", number := 76, suffix := "", textHash := "33e91ba951767577ff226dd376d6d115a1554625ad44e5795a17aaa6cd42a2cd" },
  { docId := "administrative-punishment-law-2021", number := 77, suffix := "", textHash := "de0cbc7dbe42bdae3241ec65fab90ae0558d6af9896f35f81f67b83cf08ecee6" },
  { docId := "administrative-punishment-law-2021", number := 78, suffix := "", textHash := "9f6336be4ba80d3105443f9f5fe3eda267d37b9e412bc4d496934164190f7dd1" },
  { docId := "administrative-punishment-law-2021", number := 79, suffix := "", textHash := "cd7ff6fb047ed5b74d8c5465aefd07770d986e51b269039a7e98d935fac212fe" },
  { docId := "administrative-punishment-law-2021", number := 80, suffix := "", textHash := "b7e3ce39746dc1d074f55d866ef664ca92eda76921871fb9004955e8adbefb2f" },
  { docId := "administrative-punishment-law-2021", number := 81, suffix := "", textHash := "356c6cb0f8c72a8531fd2f72030011a0a1be460f0f914e2b9c202bb5840584f5" },
  { docId := "administrative-punishment-law-2021", number := 82, suffix := "", textHash := "e4594905d820f3c693127fbf0e0d08ef8a934c74519188e329f4f423523dac59" },
  { docId := "administrative-punishment-law-2021", number := 83, suffix := "", textHash := "1b296263b83a28c12e815d544767c78850d37078ec06b877f335e88666571e6d" },
  { docId := "administrative-punishment-law-2021", number := 84, suffix := "", textHash := "eecda36da3121cfec4eee8f6e821f0b98e7f6fc125443152e5f12557a0a7d757" },
  { docId := "administrative-punishment-law-2021", number := 85, suffix := "", textHash := "70d0cb5e10f89875691d162ac811dc1c9bc7ba1da46c514113a72ad2f1f9f371" },
  { docId := "administrative-punishment-law-2021", number := 86, suffix := "", textHash := "b48b5111154c51736d5aa065a20ae9499d7eb52afc85ea83250432e3591ca151" },
]

def references : List Reference := [
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 20, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 21, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 53, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 67, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 53, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 69, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 54, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 51, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 59, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 57, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 62, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 44, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 62, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 45, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 65, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 57, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 67, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 68, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 67, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 69, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 68, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 51, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 69, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 51, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 69, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 57, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 76, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 20, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 78, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 67, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "administrative-punishment-law-2021", sourceArticle := 78, sourceSuffix := "", targetDoc := "administrative-punishment-law-2021", targetArticle := 74, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 86 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.AdministrativePunishmentLaw2021
