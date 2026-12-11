import ChinaLaw.Basic

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.Data.LaborContractLaw2012
open ChinaLaw

def document : Document := { id := "labor-contract-law-2012", family := "labor-contract-law", version := "2012", published := 20121228, effective := some 20130701, articleCount := 98, sourceHash := "ede08615cfea42f23c6650c852cd5a3a7641bd176c12b2d34428cce5822938dc", subarticles := [] }

def articles : List Article := [
  { docId := "labor-contract-law-2012", number := 1, suffix := "", textHash := "95b0567aabeb30866b8ccb465530aee1c85adb0f76c6fccf073355e58e3285f5" },
  { docId := "labor-contract-law-2012", number := 2, suffix := "", textHash := "87037f270658676dc645fbe2e69b352aefb8ffc52c396d65453ce3f8a1f8828a" },
  { docId := "labor-contract-law-2012", number := 3, suffix := "", textHash := "d3dba21b1b75bd701772736c4e28d4d3a91c9785ec671b0efc3644a979fedc15" },
  { docId := "labor-contract-law-2012", number := 4, suffix := "", textHash := "1f9944999d8088231ef62062e5177200c0fca30876c4ecece075bd522a361b8c" },
  { docId := "labor-contract-law-2012", number := 5, suffix := "", textHash := "feb50758ce8b15d624cfa805ed7d755bd5bb6cb16476713173ad1b0d4d89f26e" },
  { docId := "labor-contract-law-2012", number := 6, suffix := "", textHash := "3ffc8e9540da55b8d88bab6bcad7d2d8908cbb692578227ce3f3e083ba18ea86" },
  { docId := "labor-contract-law-2012", number := 7, suffix := "", textHash := "6c43b0ed64e17dd770846d746cc3a798bdcd71f8f5ac9598df3dfd642c85218c" },
  { docId := "labor-contract-law-2012", number := 8, suffix := "", textHash := "19ddf385f442c51b216b6afb10923708a9d172af634cccbb9126efcd78fd5dfe" },
  { docId := "labor-contract-law-2012", number := 9, suffix := "", textHash := "2da6956ad4e54217a299473418a92b109a8125b3e083e5c007dab3c2b7444ac2" },
  { docId := "labor-contract-law-2012", number := 10, suffix := "", textHash := "ceb6ec65e4fe916b4030f8acac78254f074f4ea1ba40308ce9668458437e858a" },
  { docId := "labor-contract-law-2012", number := 11, suffix := "", textHash := "15900cbc0f4cd59503b43984c74f6e1a8b9a2df8550876e6be4395529ef3cdad" },
  { docId := "labor-contract-law-2012", number := 12, suffix := "", textHash := "417b8f467e1079f6065ac7078e84d53f389955ddfb21d97e72c36fcddf041bcc" },
  { docId := "labor-contract-law-2012", number := 13, suffix := "", textHash := "edde6bf8004d81f1335fcf1816ac2700a7838c0e380f35fa2410834dfdabab8b" },
  { docId := "labor-contract-law-2012", number := 14, suffix := "", textHash := "f3a2ab544f2fbd8e983657d6aa40d41480f5582dc82c3162af227ff30072881a" },
  { docId := "labor-contract-law-2012", number := 15, suffix := "", textHash := "cca19047e1e295740ed48bdb1d9a2b8611533faf4c10e201eb93a4b7200e65bb" },
  { docId := "labor-contract-law-2012", number := 16, suffix := "", textHash := "39c0e348db6ceded71f70f33ff5d4a0e9e090f8dd173aa90de58b84edc835416" },
  { docId := "labor-contract-law-2012", number := 17, suffix := "", textHash := "dad2b7d57b5b698d396062f9909ed544fc84ec7f3b9c05921db19a66e353b546" },
  { docId := "labor-contract-law-2012", number := 18, suffix := "", textHash := "59a0a9d5b82734de5e230dcbfd9fc27f46105cd5a8eaa7b6e00990eb80eb59e5" },
  { docId := "labor-contract-law-2012", number := 19, suffix := "", textHash := "dd9a07984552f06c7f2b078b7d44e785914c8387685d104941429a47d8450e55" },
  { docId := "labor-contract-law-2012", number := 20, suffix := "", textHash := "5985350ec3c81a0db075ad2a06720136edf7cbaaed9364715cd248ec62f919a1" },
  { docId := "labor-contract-law-2012", number := 21, suffix := "", textHash := "8cd7b58aca029eb556a0a95968403cd378b250c88e6d84e02845226d32668890" },
  { docId := "labor-contract-law-2012", number := 22, suffix := "", textHash := "5222726461490aa28151da4add4fbe94049f61920a04f34b68af81bcc96ac228" },
  { docId := "labor-contract-law-2012", number := 23, suffix := "", textHash := "6df9f3ffc20fc41c6d91d4e84f44a824ba25e4744b2615e04e47b1c1a053ead2" },
  { docId := "labor-contract-law-2012", number := 24, suffix := "", textHash := "e7de49deaf5733d93fe929701c18dc8146985a99f1df7f53e2529797b3371090" },
  { docId := "labor-contract-law-2012", number := 25, suffix := "", textHash := "ede75e00bc9c1662319d8c8a9ad275a713a90a6c0c383a173279493b1c7a006d" },
  { docId := "labor-contract-law-2012", number := 26, suffix := "", textHash := "dfbdcc4fa9fbfb26f63064646cd767720ee4713d3da7146b2028c79d305bcfa2" },
  { docId := "labor-contract-law-2012", number := 27, suffix := "", textHash := "dca4fea75602c7eb81d8d6545105556cbbcc23e45ab9cbbffb17a9e73d3ba4da" },
  { docId := "labor-contract-law-2012", number := 28, suffix := "", textHash := "b6c4fb2444f6a3c669d2ffbecff0d3334a4748b687813accf1db946b69e6791c" },
  { docId := "labor-contract-law-2012", number := 29, suffix := "", textHash := "5fd5519c21d0f0dbd4997dd4ee9e2eb6facf42b899ed32bd30d78ca8a082332f" },
  { docId := "labor-contract-law-2012", number := 30, suffix := "", textHash := "368bd558fe7af96afcc04fc081f34087ca6773d8a79b4ad2a982435f6420f207" },
  { docId := "labor-contract-law-2012", number := 31, suffix := "", textHash := "3d59d0c0be5104e98085ff106e75a3c25ec8dc7378a5e05f48d939f2c0e00d2a" },
  { docId := "labor-contract-law-2012", number := 32, suffix := "", textHash := "592c51b0a1e89b81c4bd7b1607e206eed1f15e728f54e2737b00c99f35daaa2c" },
  { docId := "labor-contract-law-2012", number := 33, suffix := "", textHash := "5e4a9339582dd2e48b796273c42aa8541da2a59885339638b792c5c358167396" },
  { docId := "labor-contract-law-2012", number := 34, suffix := "", textHash := "9022ed98c20bdd5efc7d149e5364a6bd4df621115585ffe82e4f3e09ebd71fab" },
  { docId := "labor-contract-law-2012", number := 35, suffix := "", textHash := "87c6cfd0aaaaac1ee94f8b33e89cb2c39c5ea31ea3254205d2256ef602c52b8c" },
  { docId := "labor-contract-law-2012", number := 36, suffix := "", textHash := "c9ea61188f716cbc61b5c3806b3595021f9d2075be1753985d4bb402c640cb54" },
  { docId := "labor-contract-law-2012", number := 37, suffix := "", textHash := "764634e91b5bcfe4bd7f39277948fa082e95be2de176c4e9a388235cde9aad40" },
  { docId := "labor-contract-law-2012", number := 38, suffix := "", textHash := "b1608e5e5fc9d77c098ed5e32c1043404c68295a7c0305bf4b9f3ed10e131cdc" },
  { docId := "labor-contract-law-2012", number := 39, suffix := "", textHash := "1a901fc2f84b9ec0b14ed4bc20af7a421a458d8dd9efebfd34e8a07466b9eca2" },
  { docId := "labor-contract-law-2012", number := 40, suffix := "", textHash := "d2c911a2887f1a93f56bd943e0e19a21efde3932363b2070361f491d5b98f866" },
  { docId := "labor-contract-law-2012", number := 41, suffix := "", textHash := "0f40ea29ccbf8bf2f455c309a30e82dca9f5e2ede2383d949f507c75750910c2" },
  { docId := "labor-contract-law-2012", number := 42, suffix := "", textHash := "117e144351fe08bf4d45e5dec6cf8a18a64dc3cbe279e2ef0b10214d862beb0f" },
  { docId := "labor-contract-law-2012", number := 43, suffix := "", textHash := "31e6d3cc717344d23eccfc7f9fa4daa19638f1d23479b95666bfefec0d4730ed" },
  { docId := "labor-contract-law-2012", number := 44, suffix := "", textHash := "f0c3cc0360a4cb13758d9560372b143cb3012932dd786ee25608b5bd0014a3e2" },
  { docId := "labor-contract-law-2012", number := 45, suffix := "", textHash := "84a5c312372c57b0de0459d6cf929091544ed0eca2595b9709b9c40d8e69906a" },
  { docId := "labor-contract-law-2012", number := 46, suffix := "", textHash := "afc437e397fd3f046da2e4fc9e091df4930f2ac7ed283a4ef00375296ea4cd78" },
  { docId := "labor-contract-law-2012", number := 47, suffix := "", textHash := "f0870e767af0984a2168780725332d29dc454321527713c3354fa4a9d27d7b41" },
  { docId := "labor-contract-law-2012", number := 48, suffix := "", textHash := "ca5ffd57f51c81ffbce3a36e1abc93fbe4611bfcc1db631447be4f1e66177e16" },
  { docId := "labor-contract-law-2012", number := 49, suffix := "", textHash := "9753ca7a895c191e98c4253eca5331fdf38016a1888dd42cffb1db66fc8836a2" },
  { docId := "labor-contract-law-2012", number := 50, suffix := "", textHash := "b13865d6004e1c26966e7b12d2b058a26d4bf7b087972ca94cd26b58aae82fe5" },
  { docId := "labor-contract-law-2012", number := 51, suffix := "", textHash := "b2acebe4778414874c6d5439b2c65188fb3955069bb4b365521efcf9435dc16c" },
  { docId := "labor-contract-law-2012", number := 52, suffix := "", textHash := "aec134c3c3004b7ec049b70e858627ced877866a77410c01db2427984231bed8" },
  { docId := "labor-contract-law-2012", number := 53, suffix := "", textHash := "9cf08795583afe740ec36ac06c83bd47de9447015297476f2324d1385de33705" },
  { docId := "labor-contract-law-2012", number := 54, suffix := "", textHash := "e94f7f49f4ca1b90d388034ecdea68c8ef1f55dc02abbb0bd2030a0ef03dfe4f" },
  { docId := "labor-contract-law-2012", number := 55, suffix := "", textHash := "3feebce473152dc052c3808e3e453be6183401fbacedab432165a5cfe512cebb" },
  { docId := "labor-contract-law-2012", number := 56, suffix := "", textHash := "ca6a8889928c6969f7335a73f82455ea4381a92be90dd69eff54f47ade3a0630" },
  { docId := "labor-contract-law-2012", number := 57, suffix := "", textHash := "313c70175c4e71a9a8586f062c0a40ea21f9987d971afe50821992a85ed94ee9" },
  { docId := "labor-contract-law-2012", number := 58, suffix := "", textHash := "6a5c7065159fb9f858ed33b47f401e3001db66eb8a920c726e4de05f05d06092" },
  { docId := "labor-contract-law-2012", number := 59, suffix := "", textHash := "81002deb451fcfa382d2564df5fa5515f9373438a7814f9212d0d67fa864228f" },
  { docId := "labor-contract-law-2012", number := 60, suffix := "", textHash := "06b2ac6c19d6ae0259354db7f839c99ea6298e538ca46b37b886408aa34edeef" },
  { docId := "labor-contract-law-2012", number := 61, suffix := "", textHash := "01525649e9e2af0a8b8aeb4677e4a7cb9be3c7a985e4704afbf2d51877bc381f" },
  { docId := "labor-contract-law-2012", number := 62, suffix := "", textHash := "02c172e0ecc3763abc47d761756c89cfed2729acb0edc4ee357bc24cfecfd700" },
  { docId := "labor-contract-law-2012", number := 63, suffix := "", textHash := "1433e37c874bc79a790ea673dda4cd72f955aedf9c14bb35e9d4faa60289afca" },
  { docId := "labor-contract-law-2012", number := 64, suffix := "", textHash := "c77ec31a5467b01995da010054779172859b11a6be02c125091b6074b642ac6e" },
  { docId := "labor-contract-law-2012", number := 65, suffix := "", textHash := "218a194820036500157581e9519af3bb3140bbeda54fa0893131ae02dd55834b" },
  { docId := "labor-contract-law-2012", number := 66, suffix := "", textHash := "8d02e8c3b4b430195b999f3f39c53c422ebd00cfaadc489e69de74f53ced103c" },
  { docId := "labor-contract-law-2012", number := 67, suffix := "", textHash := "68cc3a69bb47f6ab2895582d0ba3ce7d1284b1035e66e25a9642798b5c5b170d" },
  { docId := "labor-contract-law-2012", number := 68, suffix := "", textHash := "64293e8302080164b231e7d9c582a83996702e4c039c7c49c3fafd5008f6059c" },
  { docId := "labor-contract-law-2012", number := 69, suffix := "", textHash := "e6a9ba9d953899f4476aa0a9d028ec957c2e41df2b6ef49b92f681fbb81e1db5" },
  { docId := "labor-contract-law-2012", number := 70, suffix := "", textHash := "99c645484dc4a1d6bafac0f0b15c1b82f252b0da451b8dd93a6ee582d7f6d584" },
  { docId := "labor-contract-law-2012", number := 71, suffix := "", textHash := "dfee7dfed61d4f70ceb83d684d2e3b0b2f4596c431572cd31cdc636f65d61e90" },
  { docId := "labor-contract-law-2012", number := 72, suffix := "", textHash := "74e839d0876cfd5713d785b3a120184fe679d16960d472480a4033b62beece76" },
  { docId := "labor-contract-law-2012", number := 73, suffix := "", textHash := "0ec6a323e1b000e078369c26586c7ab8250ec1b859440d9bff6a0c8893d5b48c" },
  { docId := "labor-contract-law-2012", number := 74, suffix := "", textHash := "328d3edbb7aaad2f75d4b6117b9f0a7eaf7b49a27476eebb77cb1bd59ba18710" },
  { docId := "labor-contract-law-2012", number := 75, suffix := "", textHash := "2950f3884e66e09fee208a292d4db987b5bddb127a93acf7f4665ffc58b05fb3" },
  { docId := "labor-contract-law-2012", number := 76, suffix := "", textHash := "667475afb07c0eeb5d2045897ce0b8f9d98af18a14b33b7edfb094521dc5c584" },
  { docId := "labor-contract-law-2012", number := 77, suffix := "", textHash := "61b3aa1a3816aec23314d04066a5d1d7933aa976e2e9f76e4d9db447f8151a4d" },
  { docId := "labor-contract-law-2012", number := 78, suffix := "", textHash := "09dc744870ce52a440512579f7660ff830cfcbb029a36d005168f7f110f2b6c3" },
  { docId := "labor-contract-law-2012", number := 79, suffix := "", textHash := "3b735a84cae1a7e7e6db1afbbcbb5f7e3a79c6f17762b3a7431a6263c2464883" },
  { docId := "labor-contract-law-2012", number := 80, suffix := "", textHash := "60bb52bfbec35fd8187ede87151d2e35df44086f519d1ac550756a0b8d60ffaf" },
  { docId := "labor-contract-law-2012", number := 81, suffix := "", textHash := "ac8f80c355fcd7aee82395a016048cd2ecbc5eb73b1065f80b0175104528b3ed" },
  { docId := "labor-contract-law-2012", number := 82, suffix := "", textHash := "efecba3ad357992de785e40e387c0aacbedd87530d86fa448ddb09d77a1f65a8" },
  { docId := "labor-contract-law-2012", number := 83, suffix := "", textHash := "f6e2c598b2f367ecf427717898500e0e5ecca8877afef2b988e073aeeb54a43f" },
  { docId := "labor-contract-law-2012", number := 84, suffix := "", textHash := "c00c321845661418cdcd49fb91c7434ee8457a8dcb590d68840044a3393c6253" },
  { docId := "labor-contract-law-2012", number := 85, suffix := "", textHash := "90b76572f76b639d6a4600a8daccce21d64d5e9a470cd697dbdbf38f0c6a12c9" },
  { docId := "labor-contract-law-2012", number := 86, suffix := "", textHash := "cebfebef792afe4bd210767d47da2e89b6eda3df7ca5eb5824126572af1a4964" },
  { docId := "labor-contract-law-2012", number := 87, suffix := "", textHash := "7185d4d42271f6f6807ec7cfd7a8b41c3f1a0ba526815cae34335150c174daf3" },
  { docId := "labor-contract-law-2012", number := 88, suffix := "", textHash := "7544a492a7f8305ab45da0daa6c3b7710677719cd96886178baff0349b3461b2" },
  { docId := "labor-contract-law-2012", number := 89, suffix := "", textHash := "2acc2c77c99315f6d647fd43667108bafadd678613c6db223347d997c88ba03c" },
  { docId := "labor-contract-law-2012", number := 90, suffix := "", textHash := "8faa7af000040a9a4b53e3a934da7521c1e2a9aa3d9d9e2a487e272361833ad0" },
  { docId := "labor-contract-law-2012", number := 91, suffix := "", textHash := "aab1b550c4c7a266e6fbfe69bce8a5621267c6edf8045f6032cc3cf3690b6a56" },
  { docId := "labor-contract-law-2012", number := 92, suffix := "", textHash := "774542cc136c112f2c0de65cc91cf29e417008a9761a1cc9d869e8f12d753f7e" },
  { docId := "labor-contract-law-2012", number := 93, suffix := "", textHash := "cd9fe61a140a2c5196088e63fe2a1f226102748681db55554e598549f41a3f42" },
  { docId := "labor-contract-law-2012", number := 94, suffix := "", textHash := "b1d4e367da32599d036d98037659d7347e43d6a1768e30fa2f99ac91c6b33db5" },
  { docId := "labor-contract-law-2012", number := 95, suffix := "", textHash := "aedb1a58e3837da507d6db8446b713b8429089a089bd5c53e5dd836339338d3a" },
  { docId := "labor-contract-law-2012", number := 96, suffix := "", textHash := "04646d1fa7fd648ab872567fe99a726a7ed36b5240077a7b2deb09e54d50c80b" },
  { docId := "labor-contract-law-2012", number := 97, suffix := "", textHash := "3ffea48bf0d06be28a2a7d2a886fa7397f2863a5831060901a4b0425cf235c64" },
  { docId := "labor-contract-law-2012", number := 98, suffix := "", textHash := "baa6c719446474fc2043b383f788f82466293061062476b3e129beece0e2284e" },
]

def references : List Reference := [
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 14, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 39, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 14, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 40, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 21, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 39, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 21, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 40, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 25, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 22, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 25, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 23, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 38, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 26, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 39, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 26, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 42, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 40, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 42, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 41, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 45, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 42, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 46, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 38, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 46, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 36, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 46, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 40, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 46, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 41, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 46, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 44, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 48, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 87, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 58, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 17, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 65, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 36, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 65, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 38, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 65, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 39, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 65, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 40, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 86, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 26, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 87, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 47, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 97, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 14, targetSuffix := "", kind := "explicit_same_law", resolved := true },
  { sourceDoc := "labor-contract-law-2012", sourceArticle := 97, sourceSuffix := "", targetDoc := "labor-contract-law-2012", targetArticle := 46, targetSuffix := "", kind := "explicit_same_law", resolved := true },
]

def numbers : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98]
def subarticles : List (Nat × String) := []
theorem subarticles_complete : (articles.filter (fun a => a.suffix != "")).map (fun a => (a.number, a.suffix)) = subarticles := by rfl
def proofDocuments : List Document := [document]

theorem article_count : articles.length = 98 := by decide +kernel
theorem numbers_contiguous : contiguousFromOne numbers = true := by decide +kernel
theorem numbers_nodup : numbers.Nodup := by decide +kernel
theorem subarticles_nodup : subarticles.Nodup := by decide +kernel
theorem metadata_valid : Document.valid document = true := by decide +kernel
theorem resolved_references_key_ok : (references.filter (fun r => r.resolved)).all (fun r => Reference.keyOk r proofDocuments) = true := by decide +kernel
def unresolved : List Reference := [
]
theorem unresolved_references_missing : unresolved.all (fun r => Reference.targetKeyMissing r proofDocuments) = true := by decide +kernel

end ChinaLaw.Data.LaborContractLaw2012
