import ChinaLaw.Basic
import ChinaLaw.Data.Constitution2018

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.LegislationLaw2023
open ChinaLaw

def document : Document := { id := "legislation-law-2023", family := "legislation-law", version := "2023", published := 20230313, effective := some 20230315, articleCount := 120, sourceHash := "9a0d451088f1360af2a97e8ce777a0c45b42991d90fba2288ed9a8d6f2c328ad", subarticles := [] }

def articles : List Article := [
  { docId := "legislation-law-2023", number := 1, suffix := "", textHash := "135415a5b4f9adf12a969db4570f76f046fecb82e4e4800104ac057558810551" },
  { docId := "legislation-law-2023", number := 2, suffix := "", textHash := "a1b689e583bafbf95a880ec31a7df6cb18315ff7471f412558dc13e545f1a366" },
  { docId := "legislation-law-2023", number := 3, suffix := "", textHash := "54a27ed534460f2f868c0c2b2cbb798243fd08c6743bd4223714d60e5ca0376e" },
  { docId := "legislation-law-2023", number := 4, suffix := "", textHash := "8e00c32ea88a5c53408ec951f358711ecf8653ae1d79fe97d95dedf5e7babc5a" },
  { docId := "legislation-law-2023", number := 5, suffix := "", textHash := "a4a634097d15194ce3df7aa02b887c4df34c075f3d0554d67a71c0676c6a6459" },
  { docId := "legislation-law-2023", number := 6, suffix := "", textHash := "9a491e66f633085e6d913008bf710f79d643f4a28bf0650f18349212170eea41" },
  { docId := "legislation-law-2023", number := 7, suffix := "", textHash := "e3ff107641f882e4da390fa88e6ca9a273c9277ca4600001e591e94cd11bee8f" },
  { docId := "legislation-law-2023", number := 8, suffix := "", textHash := "b66cb0ca099c9f084980d5f1c1e0c9035e81a42bfb12f29e9322759609fad98d" },
  { docId := "legislation-law-2023", number := 9, suffix := "", textHash := "567f66de6620985e12562fa7b4fd91c01190565e2c5ac1908737989afcd96812" },
  { docId := "legislation-law-2023", number := 10, suffix := "", textHash := "21a52ba0ca9b395f0af8701debe1b47e0061cfec24cde4a369237ee32f055e67" },
  { docId := "legislation-law-2023", number := 11, suffix := "", textHash := "747b766ad5a3db4d6ea8a8fe28775f1d85509eb9f55163da71526a29951fcf24" },
  { docId := "legislation-law-2023", number := 12, suffix := "", textHash := "718c737c23e3536d6bca82328a0c1a4f5068f02a4ab18d09b351b69fe43badde" },
  { docId := "legislation-law-2023", number := 13, suffix := "", textHash := "e0b6507504366413b10835bf3aeb3f765ed3e6c29e46c06874dfffa49b1e94f3" },
  { docId := "legislation-law-2023", number := 14, suffix := "", textHash := "302f72e6281abdaa56f79ea8e31c2465cd7700447f2af51b77b9ab2be5221edb" },
  { docId := "legislation-law-2023", number := 15, suffix := "", textHash := "3da616abaf732dee86d8e3e304a7135db6a4b95bf133487b3d3447c60c000896" },
  { docId := "legislation-law-2023", number := 16, suffix := "", textHash := "957a3a02d6b1cfa244165c01bb7737d4c07635faa78dbe569399cd1af2d3572f" },
  { docId := "legislation-law-2023", number := 17, suffix := "", textHash := "e9c48b19e60a497e183f6a05191295ae7a5b2587e9a7b6ee9cd95d27c9c91d9f" },
  { docId := "legislation-law-2023", number := 18, suffix := "", textHash := "ddd75f6d14b5be36f3447417abd63498d9e264e98ca3df1934efaf4309d839be" },
  { docId := "legislation-law-2023", number := 19, suffix := "", textHash := "c64892c619e3de79439cd5d4c134a341d39eca56695265cd542135c983ff2cd3" },
  { docId := "legislation-law-2023", number := 20, suffix := "", textHash := "a4a2687df882d2d7ada26a16e8fd1a6333852cbdfd85ea71d1a388daa5bf3c3f" },
  { docId := "legislation-law-2023", number := 21, suffix := "", textHash := "a6883ae3632c1b6ecf23fe15484713caf739cae6fc5cb22b1f45de256fb7d688" },
  { docId := "legislation-law-2023", number := 22, suffix := "", textHash := "50acc0196f5605cb28bbe68c04489cd7a9addecb7e8928bc80e94bc44b40f9b2" },
  { docId := "legislation-law-2023", number := 23, suffix := "", textHash := "1bd496645ff5afc4c3c5a6d482e3f3920437db6436fdad02cffe1d102b6a0a1b" },
  { docId := "legislation-law-2023", number := 24, suffix := "", textHash := "0c8d797335a95cd3da9d4a49dc77f535660b6721360f870fa37b0fb87ee18f5a" },
  { docId := "legislation-law-2023", number := 25, suffix := "", textHash := "c7011e8d4d31f250cf41a2d9741302cd0f28ff40bfdf01bfe7854ef73503c534" },
  { docId := "legislation-law-2023", number := 26, suffix := "", textHash := "da0362728dc64f1fb600a1d814a53f606b5eea61c5c8c0af6e32d698e2b6c8c6" },
  { docId := "legislation-law-2023", number := 27, suffix := "", textHash := "ee5d54ffd3750a4cfc96b9ba46d8623529c9c3c54437040ddc7579f3a73c4955" },
  { docId := "legislation-law-2023", number := 28, suffix := "", textHash := "9e5729b984ca75f2711cc86dcbfc7c9e896931e889cbf1a1339a5016c3916a0a" },
  { docId := "legislation-law-2023", number := 29, suffix := "", textHash := "0b2929767a0259fb33fa4beea727fbdc16e0e48713f42033872ff3dd0dadfce6" },
  { docId := "legislation-law-2023", number := 30, suffix := "", textHash := "72efe817d6e32e8d1bfe9a5b9f8ea8927bea8aa60391002c540e06634a973f52" },
  { docId := "legislation-law-2023", number := 31, suffix := "", textHash := "cd7a3bf78f7ed2701530130473937e8e473a0f73d9351f3294279974f6579330" },
  { docId := "legislation-law-2023", number := 32, suffix := "", textHash := "eb51cd56c8df7eedd6c3876144a331e3ba71e726b18bf58e8f284a47780d2ceb" },
  { docId := "legislation-law-2023", number := 33, suffix := "", textHash := "559df92e3eed62f5621d8349be326af9598c551595bebc7bb1b4f2f15ac8d24b" },
  { docId := "legislation-law-2023", number := 34, suffix := "", textHash := "ce197804c988b59fae5939962f00617a75b17a15b821a1452d8a90324118168a" },
  { docId := "legislation-law-2023", number := 35, suffix := "", textHash := "ad33663b5ef2a9ccd79ebed2242e71c2d8fe63ca0fc00e8645a26bcce99f8126" },
  { docId := "legislation-law-2023", number := 36, suffix := "", textHash := "4147c6f759ef364ed149f70ff5ae98257d6c88a6f8152cd7b2eaf86bb616b81f" },
  { docId := "legislation-law-2023", number := 37, suffix := "", textHash := "05c3286af51424e8bc34cb0b3a9a5a37f0f7fe45fb79f73006e614ec87aaf21a" },
  { docId := "legislation-law-2023", number := 38, suffix := "", textHash := "e1ef701f23d48470dbd54975b49e473814f30451a06c34ccf640081cb7873c73" },
  { docId := "legislation-law-2023", number := 39, suffix := "", textHash := "b6965d5c5803be471cad0c52bb791a5dc471360ca4b50772b8d38547e81c016b" },
  { docId := "legislation-law-2023", number := 40, suffix := "", textHash := "2abcddcc6c668d879fd64ab405e0f7ff1fe79c89bbff2bef5702eff56c10f023" },
  { docId := "legislation-law-2023", number := 41, suffix := "", textHash := "fe5684f97e2807b551463af894cae187d582c13048426653d622a2c65fd2a85c" },
  { docId := "legislation-law-2023", number := 42, suffix := "", textHash := "7892f8c9d8fe0636aa67aad9a41788c0283167659a295799dadea7b9c239cfaf" },
  { docId := "legislation-law-2023", number := 43, suffix := "", textHash := "22dd8d24bde3910f07f8c845a93dc5afbdbbbba8ca199039ccb2db2cafd47899" },
  { docId := "legislation-law-2023", number := 44, suffix := "", textHash := "66045db7214f9288f90323b028e6d9c738d0542bd0197be9c2d08468e1b5f1b7" },
  { docId := "legislation-law-2023", number := 45, suffix := "", textHash := "6438d523975462e262b710ba5626861c29f06043bdbf47382b63852abd356e9f" },
  { docId := "legislation-law-2023", number := 46, suffix := "", textHash := "ad4c5d1e1d15791ea748ed74d642b130359934fdf0b4aca4afe6f0f6d460d9b3" },
  { docId := "legislation-law-2023", number := 47, suffix := "", textHash := "0b80a873438ad0aa48c551c5dab8f65f939ef28ee0acf6dc744da4f627e04b29" },
  { docId := "legislation-law-2023", number := 48, suffix := "", textHash := "6c92f8b5237d5b83678a9886f9e886ddad3d94a83cc274f4241eca3bffbfff1d" },
  { docId := "legislation-law-2023", number := 49, suffix := "", textHash := "47d76b3dc8aa4e441881b45eebb6f625284d34a1241a25d0fcc96c81ac6751f5" },
  { docId := "legislation-law-2023", number := 50, suffix := "", textHash := "292080007229773175b8d945bd9be9cd6acbeda79a313273d6c96abea8ce2c58" },
  { docId := "legislation-law-2023", number := 51, suffix := "", textHash := "cb497348269250be79bf4d41fbe9f190c35d26b032c5d0c927bb11158a27d8e8" },
  { docId := "legislation-law-2023", number := 52, suffix := "", textHash := "0988e8ca3213627752c49c8f601d618be771403ae98c64c415065ca427342bf2" },
  { docId := "legislation-law-2023", number := 53, suffix := "", textHash := "a3a13c8ff9868fc287e85e61d91a78cda75e1a49a1e72b14ad28399466aa538c" },
  { docId := "legislation-law-2023", number := 54, suffix := "", textHash := "22d254c04c3fb0159e72318bdc7cb544743fefc94f62966ea1ccb16d357d9778" },
  { docId := "legislation-law-2023", number := 55, suffix := "", textHash := "f3924323b051776ad60448783948991396ec24ce61965d6b93db4bacb0c07cb5" },
  { docId := "legislation-law-2023", number := 56, suffix := "", textHash := "44be07110d0e6c18277951ff62490b952797f1078cda47812f5a73946cb72de6" },
  { docId := "legislation-law-2023", number := 57, suffix := "", textHash := "1c00ba8475303c7bdadcca9cc35836d12ed60d1555eae18c268537b73092a0e2" },
  { docId := "legislation-law-2023", number := 58, suffix := "", textHash := "54e3876bc4eb6298a169b1a3d118b8273feecf42b44eb750e633df9fa269f91c" },
  { docId := "legislation-law-2023", number := 59, suffix := "", textHash := "55960bb2fa7df3f722198620a5454bf6b545f4ebd7086bbd1ac037c60178c258" },
  { docId := "legislation-law-2023", number := 60, suffix := "", textHash := "2993bf3c5572bad9c701c1c760cd5196eba9c4e16ad63018df8876fed0ffd7b2" },
  { docId := "legislation-law-2023", number := 61, suffix := "", textHash := "11b50a72b00f143baf8e294d14e0b9ec82f551cb875c81dffaa5a501deca268e" },
  { docId := "legislation-law-2023", number := 62, suffix := "", textHash := "7da9d2115f8609831e92c5e4bd15c2416f8a2e2f75cf10acec6f10934851d9f6" },
  { docId := "legislation-law-2023", number := 63, suffix := "", textHash := "8704c09279dd5eaa1c336a1580184af501b0314fa20bcf38455b302105e6b2a3" },
  { docId := "legislation-law-2023", number := 64, suffix := "", textHash := "f3610cd50d64b243ceb9dce80acf302247faa16c72ff61d6ecc8d8639aff0d3d" },
  { docId := "legislation-law-2023", number := 65, suffix := "", textHash := "8af991d7fcfcc59c8e16874b28a11e77d1fc3d9bd6f7cce560796befff8b9cf2" },
  { docId := "legislation-law-2023", number := 66, suffix := "", textHash := "12a96e9daa4794cc5d77694a32acf622dd717c15a9c95215bcb4126c1cc021c9" },
  { docId := "legislation-law-2023", number := 67, suffix := "", textHash := "1ca0086cd3ae8976cb8071d71e08ba3aad9903f9383cde370095f4b108c93ed4" },
  { docId := "legislation-law-2023", number := 68, suffix := "", textHash := "42e10c0b8134f2b2406e0f6994abcaa23325117f8e9f528a9f7074f3c95b3b6a" },
  { docId := "legislation-law-2023", number := 69, suffix := "", textHash := "02149224b626ff091349352347cf0d0fb227dd6f0d00fd14fde1ebd18c43d369" },
  { docId := "legislation-law-2023", number := 70, suffix := "", textHash := "47e5258a76b430aac30af80dc35503120b7ecf2931956567401f61ff3a6ee971" },
  { docId := "legislation-law-2023", number := 71, suffix := "", textHash := "02dd9b6f5f40069e2d9556be6258916250eda563e3abd83c141c5c5bdf4f525b" },
  { docId := "legislation-law-2023", number := 72, suffix := "", textHash := "be817fa26c13494f895a8fb6cd55c5b590df4813d7574d4d8e656993fed62434" },
  { docId := "legislation-law-2023", number := 73, suffix := "", textHash := "43eed4a7c14203f8f987be4415e23c392eb465331a65976bd26f47eac5d5af83" },
  { docId := "legislation-law-2023", number := 74, suffix := "", textHash := "53ce641b14bb2b619aba8b21ebab830d509693dce7d686297bc7983742410bc9" },
  { docId := "legislation-law-2023", number := 75, suffix := "", textHash := "b9e073506d825e68d4d3ab0114edb252613740b99aaafd988b5464300123b619" },
  { docId := "legislation-law-2023", number := 76, suffix := "", textHash := "8398d9b93287e7c3c785eb8e3adbf7c4ed44f4398ac8c0ebfeaf0b08f97e85f7" },
  { docId := "legislation-law-2023", number := 77, suffix := "", textHash := "8cd53e46e996e74b9ef040d0ca2020121f9764902c38a176f20c7b95bfddf449" },
  { docId := "legislation-law-2023", number := 78, suffix := "", textHash := "105324d7fefc09aac57eaba01b624bbdda370066d6d1fc564b04b3a9df88fb72" },
  { docId := "legislation-law-2023", number := 79, suffix := "", textHash := "d25baf121791c28b1eb96a8b65e9582a43e997fa92cc1855bb80f68740192c02" },
  { docId := "legislation-law-2023", number := 80, suffix := "", textHash := "f0d9b5ec161b502c4b58df19b370d6861a6006ffce570e534e1eb48c1e4bf5b5" },
  { docId := "legislation-law-2023", number := 81, suffix := "", textHash := "be9c084ccb9897b00c55c5dcff693fbb5e912e908c78791598cfd3cd5dc6fea5" },
  { docId := "legislation-law-2023", number := 82, suffix := "", textHash := "a8e02d27fad392720298bc4bcf6de798a2b41d4dd03bf1bf989e5e3c35ba344b" },
  { docId := "legislation-law-2023", number := 83, suffix := "", textHash := "71d055337e9bfb4b3949b0a74d07c452a13ba56ab0f0de1c0b3a6c40f8794ad6" },
  { docId := "legislation-law-2023", number := 84, suffix := "", textHash := "65725e28fbd099f42279475c7a23c59102c04c4fbc40332944ee039eee607a5f" },
  { docId := "legislation-law-2023", number := 85, suffix := "", textHash := "a56560eb961f14273c60ba6a2b59b0bf944dd802ad278fb51af009ab2b264d72" },
  { docId := "legislation-law-2023", number := 86, suffix := "", textHash := "0625f1d85c6895367b7040ae5bb6d51483cb9ae62b002fa7fc9277b76d38e1e3" },
  { docId := "legislation-law-2023", number := 87, suffix := "", textHash := "19f1b893ceb94fcd4748147a3e3f161de6a6b89d5e5d6c36d989c50194693ee5" },
  { docId := "legislation-law-2023", number := 88, suffix := "", textHash := "32e4c7196dae7e1c34193f0c6c6b5b38a8ce584c453b61beaa07b625beff2079" },
  { docId := "legislation-law-2023", number := 89, suffix := "", textHash := "7e7b591eafb887dbcf84012f759810a65f7f35e4e087407d1b15efea80b8d586" },
  { docId := "legislation-law-2023", number := 90, suffix := "", textHash := "3edfcca96cd5e72c7eca80af7f3670237ea66e50ce38d2efd8bcc4e0d5e99550" },
  { docId := "legislation-law-2023", number := 91, suffix := "", textHash := "0e62dcb90a843a5df7ca6ad2e63b53362db58aeb25e592bfcce755a9bc08d011" },
  { docId := "legislation-law-2023", number := 92, suffix := "", textHash := "c116fd34cc10c9c3c08d2a75496dc9680024f624540b11dcc1b46e709ab10732" },
  { docId := "legislation-law-2023", number := 93, suffix := "", textHash := "7da2c808ebafcc9891575a24ccc188da35ba38fd432897fa220241be5f8bf6ed" },
  { docId := "legislation-law-2023", number := 94, suffix := "", textHash := "d612c3b13a819436a0a9abaa6c5f30cdfd49e2ab521c9de9a20043e65b9211ac" },
  { docId := "legislation-law-2023", number := 95, suffix := "", textHash := "c98373197d49df66863a86b8844452fdd2467df88fb55a4c4796737ab61a4740" },
  { docId := "legislation-law-2023", number := 96, suffix := "", textHash := "5dee30291e7dbe5be21ac24f361b872853755d5116b752882f429626b3f2124a" },
  { docId := "legislation-law-2023", number := 97, suffix := "", textHash := "c2c88939ed4658136c04354af100d34116e95ae802541b45c35afe12bd308e6d" },
  { docId := "legislation-law-2023", number := 98, suffix := "", textHash := "f3883bb95eb61177bfac14ab8682cfb20b82cf9e56c1428a9c572583327f0616" },
  { docId := "legislation-law-2023", number := 99, suffix := "", textHash := "18842c08226f8f24b7a7fa72423b008f45e4b53691de133c93ea6fb7dd555073" },
  { docId := "legislation-law-2023", number := 100, suffix := "", textHash := "1b2baf4b9c7b54ad12fbea8ee5cf587698562daf42f3c29be6855d63e9acd874" },
  { docId := "legislation-law-2023", number := 101, suffix := "", textHash := "ad528fe3f6a94fd0c9ae63f1431db1c4cb524896f15bf2e73e84cd80702eed6a" },
  { docId := "legislation-law-2023", number := 102, suffix := "", textHash := "f2ee77cea283276cea62d9478ccedd88b4cee9ff817a284b3d932a959c57cec9" },
  { docId := "legislation-law-2023", number := 103, suffix := "", textHash := "8471e1ee4653904113f9528130e6e7e2b575aada14a7b0436a5fcd9a39e27d25" },
  { docId := "legislation-law-2023", number := 104, suffix := "", textHash := "168b8e8c3d17f674e26331c85aba827da2635ea37bfb31dcbb031187bb4b2919" },
  { docId := "legislation-law-2023", number := 105, suffix := "", textHash := "dc5c061d79719fbad6a00ecd8bfdc19ad8cf18b85d0d6c8d2f6a7b1278d4acab" },
  { docId := "legislation-law-2023", number := 106, suffix := "", textHash := "e4021d73c10b8d89a6e9d61f5925c98435c06e0d6a999c6fb3e94639679fc894" },
  { docId := "legislation-law-2023", number := 107, suffix := "", textHash := "72b283849a925ab1f5eb559543fa60fc4ba52a9593ca5f7e0f93a47da349313b" },
  { docId := "legislation-law-2023", number := 108, suffix := "", textHash := "a18d137070b926f6c6aad4cd3f37def55d563e72f863c876433d3c82d981a3a1" },
  { docId := "legislation-law-2023", number := 109, suffix := "", textHash := "ea8d89639277ef24e13a07aac9ed66c50af6825d0dcf22500935fd5a04b2e8a5" },
  { docId := "legislation-law-2023", number := 110, suffix := "", textHash := "cf5969489e7ba2d0c4edda8ff302663dc256236602f15d938c5b002f44ab738b" },
  { docId := "legislation-law-2023", number := 111, suffix := "", textHash := "1d06112df4df526f955b605b3fc9f44b4fe0d6c7f456a44b6e53096b14a0fcb3" },
  { docId := "legislation-law-2023", number := 112, suffix := "", textHash := "be521b3db2479caf432f1ceca4b4302c0ad96e0d32ff03ba8a2cde296b3f7c9a" },
  { docId := "legislation-law-2023", number := 113, suffix := "", textHash := "fd8d4de7a25b8db77c3a99b95817299d1465eaf9ee624acfeb2d12cb85c9b09d" },
  { docId := "legislation-law-2023", number := 114, suffix := "", textHash := "48da61a078e47a38f9aff57cc158bef06617f10ed7af4d1c2c9f9d17b5b9b9ab" },
  { docId := "legislation-law-2023", number := 115, suffix := "", textHash := "98d75641b9c17e147b29bef2f1c57c66b9f15cce0fb7834caab9b953116b5e4f" },
  { docId := "legislation-law-2023", number := 116, suffix := "", textHash := "22aeb2d0f5f1e40553166a38b162744e98dd63fb969fe7aa10c85f7d6e6614b7" },
  { docId := "legislation-law-2023", number := 117, suffix := "", textHash := "40c7fe0d7c111adcfe1b960d99abf4a5e20c74ea1dc2639f0286208c537e92df" },
  { docId := "legislation-law-2023", number := 118, suffix := "", textHash := "5a70c21e64df3dfcab8c000da40845d567cff2a98cec7a440430c0cb46e6a1be" },
  { docId := "legislation-law-2023", number := 119, suffix := "", textHash := "c4231f77ec59c2148560b976ce06b1649d188a9020575d8b6145b1cd23f1b46f" },
  { docId := "legislation-law-2023", number := 120, suffix := "", textHash := "5a7a70b5676e673958730a032f0148dc14236da0aa5184941d6a2461490011bf" },
]

def references : List Reference := [
  { sourceDoc := "legislation-law-2023", sourceArticle := 12, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 11, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 72, sourceSuffix := "", targetDoc := "constitution-2018", targetArticle := 89, targetSuffix := "", kind := "cross_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 82, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 11, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 82, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 81, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 107, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 108, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 108, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 85, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "legislation-law-2023", sourceArticle := 119, sourceSuffix := "", targetDoc := "legislation-law-2023", targetArticle := 48, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document, ChinaLaw.Data.Constitution2018.document]

theorem article_count : articles.length = 120 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.LegislationLaw2023
