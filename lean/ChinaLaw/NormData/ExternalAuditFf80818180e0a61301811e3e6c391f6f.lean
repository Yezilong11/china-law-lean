import ChinaLaw.Norms
import ChinaLaw.Data.ExternalAuditFf80818180e0a61301811e3e6c391f6f

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace ChinaLaw.NormData.ExternalAuditFf80818180e0a61301811e3e6c391f6f
open ChinaLaw ChinaLaw.Norms

def norms : List Norm := [
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a1-n1", ordinal := 1, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 1, suffix := "", kind := .purpose, actor := "未标明", action := "第一条　为了科学、有效地开展海关统计工作，保障海关统计的准确性、及时性、完整性，根据《中华人民共和国海关法》和《中华人民共和国统计法》的有关规定，制定本条例", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "e6779209586b1013b140cef3b438dcbc25790f3bf425d496cd53aeaa456bba99", amounts := [], periods := [], openConcepts := ["及时"] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a2-n1", ordinal := 2, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 2, suffix := "", kind := .other, actor := "未标明", action := "第二条　海关统计是海关依法对进出口货物贸易的统计，是国民经济统计的组成部分", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "8485947de6b810fb48ced2061aa8a0a6b35fa2e4625f91d41fff8329f92c67e9", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a3-n1", ordinal := 3, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 3, suffix := "", kind := .other, actor := "未标明", action := "第三条　海关总署负责组织、管理全国海关统计工作", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "dcd1a24b2cd28e362c054912f5d8b84e2b1f5bdd01a6bc3f4e5e166f6b7c43b8", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a3-n2", ordinal := 4, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 3, suffix := "", kind := .duty, actor := "机构", action := "依照《中华人民共和国统计法》、《中华人民共和国统计法实施条例》及本条例的规定履行职责", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "89f03075b94c9e4e122222b04eef18301fe070798e2aca51eca11034958b63d7", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a4-n1", ordinal := 5, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 4, suffix := "", kind := .other, actor := "未标明", action := "第四条　实际进出境并引起境内物质存量增加或者减少的货物，列入海关统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "8ab71ccfa3cc6d826ddd1c04c6985e956fefcf58c88586cc41fff8762084642e", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a5-n1", ordinal := 6, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 5, suffix := "", kind := .other, actor := "未标明", action := "第五条　下列进出口货物不列入海关统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "f06cfefc1e83f1c13496777dd4672ec008fc07e86546d500ba8cc9cba82fae6b", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a6-n1", ordinal := 7, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 6, suffix := "", kind := .definition, actor := "未标明", action := "第六条　进出口货物的统计项目包括：", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "62f4f6453c9f9a348ee01d6fc4746bb22c1687c324f6f662c467f69adae4be75", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a6-n2", ordinal := 8, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 6, suffix := "", kind := .duty, actor := "未标明", action := "海关总署可以对统计项目进行调整", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "5be0df5a562e8ce73a317e041e37b864a1154a16b710a08ae2a31b9bd34d69bb", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a7-n1", ordinal := 9, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 7, suffix := "", kind := .procedure, actor := "未标明", action := "第七条　进出口货物的品名及编码，按照《中华人民共和国海关统计商品目录》归类统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "ad8a36e4f3e16e0f1000d1325a9efe876b3bd39003231fd21ed15c2a8b0b2dd0", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a7-n2", ordinal := 10, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 7, suffix := "", kind := .procedure, actor := "未标明", action := "进出口货物的数量，按照《中华人民共和国海关统计商品目录》规定的计量单位统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "78996487eed0c61e58961dde8966e8d04cce918dc1503a3d94405188551534fd", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a8-n1", ordinal := 11, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 8, suffix := "", kind := .procedure, actor := "未标明", action := "第八条　进口货物的价格，按照货价、货物运抵中华人民共和国境内输入地点起卸前的运输及其相关费用、保险费之和统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "4fded461df745902a6824427199bd5de3de75187265692b0e906877e3ba5daab", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a8-n2", ordinal := 12, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 8, suffix := "", kind := .duty, actor := "未标明", action := "予以扣除", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "ba7b6e6e28c7ff69f9cbf067c713463364cac15c44a0a39d109e0d1f8643e25c", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a9-n1", ordinal := 13, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 9, suffix := "", kind := .duty, actor := "未标明", action := "分别统计其原产国（地区）、启运国（地区）和境内目的地", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "9ce75a46b9e31fc120544d8bc4949e5a020c576a5c1d64005a8da7b6f5c3d4fd", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a9-n2", ordinal := 14, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 9, suffix := "", kind := .duty, actor := "未标明", action := "分别统计其最终目的国（地区）、运抵国（地区）和境内货源地", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "db2ab33038bf064c1d7e270de077c9bb490729757d0fb5999c958a33c0766ae6", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a10-n1", ordinal := 15, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 10, suffix := "", kind := .procedure, actor := "未标明", action := "第十条　进出口货物收发货人，按照从事进出口经营活动的法人、其他组织或者个人统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "9e79c98eed69492d0e754789b9475a72b459857e0f81713e20ecb66349b1734c", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a11-n1", ordinal := 16, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 11, suffix := "", kind := .procedure, actor := "未标明", action := "第十一条　进出口货物的贸易方式，按照海关监管要求分类统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "7b202793e42431982a556f84cde33605955bb9f13ebfb7ae56ded25e72612402", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a12-n1", ordinal := 17, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 12, suffix := "", kind := .definition, actor := "未标明", action := "水路运输、铁路运输、公路运输、航空运输及其他运输方式", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "71660cfda4dff8a4ac1b7b8cfe6454cfad30de9b5931a970927934e9dad4f84b", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a13-n1", ordinal := 18, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 13, suffix := "", kind := .procedure, actor := "未标明", action := "第十三条　进口货物的日期，按照海关放行的日期统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "e591abfbf5f11cfdf6de308d8f46a3ddf73803ae519cc39f49ccc61f25695366", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a13-n2", ordinal := 19, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 13, suffix := "", kind := .procedure, actor := "未标明", action := "出口货物的日期，按照办结海关手续的日期统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "f582dbfe86f6cc68893143ce79e005cba8e353e1efddfa446fdcab8a7674aef2", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a14-n1", ordinal := 20, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 14, suffix := "", kind := .other, actor := "未标明", action := "第十四条　进出口货物由接受申报的海关负责统计", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "6876e0b5ac26547bebccd1d8946b7cfc7c2eec11b091b0b601719157b91ab88a", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a15-n1", ordinal := 21, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 15, suffix := "", kind := .definition, actor := "未标明", action := "海关统计原始资料以及以原始资料为基础采集、整理的相关统计信息", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "42fbbfe6e8256a6d8260267c1449b2337d5c0d5988a8ef5caa07cec830376233", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a15-n2", ordinal := 22, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 15, suffix := "", kind := .definition, actor := "未标明", action := "海关统计原始资料，是指经海关确认的进出口货物报关单及其他有关单证", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "95d2b6bf894d5b18b1c963cd2a34740481f70e94c406da17b1233991e3916c31", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a16-n1", ordinal := 23, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 16, suffix := "", kind := .duty, actor := "未标明", action := "定期、无偿地向国务院有关部门提供有关综合统计资料", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "760ce1d4bec1adb12368e364fdb3ac657c5f00098e41293d5ae5a5e09e8ecc1b", amounts := [], periods := [], openConcepts := ["定期"] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a16-n2", ordinal := 24, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 16, suffix := "", kind := .duty, actor := "未标明", action := "定期、无偿地向所在地省、自治区、直辖市人民政府有关部门提供有关综合统计资料", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "a8a2bf8c60eccad375874efaf5fd0a0969d739f9ad35dc84fcdcd528ab1412d5", amounts := [], periods := [], openConcepts := ["定期"] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a17-n1", ordinal := 25, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 17, suffix := "", kind := .duty, actor := "未标明", action := "建立统计资料定期公布制度，向社会公布海关统计信息", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "704be992de0f4768dd0c9e24cb03f27223d4e681840b79e6212695c68d8f67d4", amounts := [], periods := [], openConcepts := ["定期"] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a17-n2", ordinal := 26, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 17, suffix := "", kind := .duty, actor := "未标明", action := "提供统计服务", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "e003036bab79e71c2670521b9b7be65d456b54739a3c8a6162d16f614d2f006f", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a18-n1", ordinal := 27, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 18, suffix := "", kind := .other, actor := "未标明", action := "第十八条　海关统计人员对在统计过程中知悉的国家秘密、商业秘密负有保密义务", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "3386ba6f8e615cb7532c27edec5c693f5335b88781647bfd7d8063c796043b2a", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a19-n1", ordinal := 28, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 19, suffix := "", kind := .duty, actor := "当事人", action := "予以核实，并解答有关问题", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "9aae18a7557e7ca217405f3249c17aa6f65f2c9a8c21caf6ecc8eada09a66e7e", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a20-n1", ordinal := 29, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 20, suffix := "", kind := .duty, actor := "当事人", action := "申报的项目有疑问的，可以向当事人提出查询，当事人应当及时作出答复", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "c9152f55790027a278df224da1222ce4453593baed10d1db996fa07be0b312d8", amounts := [], periods := [], openConcepts := ["及时"] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a21-n1", ordinal := 30, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 21, suffix := "", kind := .duty, actor := "当事人", action := "申报的项目未申报或者申报不实影响海关统计准确性的，海关应当责令当事人予以更正，需要予以行政处罚的，依照《中华人民共和国海关行政处罚实施条例》的规定予以处罚", conditions := ["第二十一条　依法应当申报的项目未申报或者申报不实影响海关统计准确性的，海关应当责令"], exceptions := [], consequence := "责令当事人予以更正，需要予以行政处罚的，依照《中华人民共和国海关行政处罚实施条例》的规定予以处罚", refs := [], quoteHash := "1ea22075b0fb3a004367241a344599a57a7e44c0e2026580516f7a79923acc47", amounts := [], periods := [], openConcepts := [] },
  { id := "external-audit-ff80818180e0a61301811e3e6c391f6f-a22-n1", ordinal := 31, docId := "external-audit-ff80818180e0a61301811e3e6c391f6f", article := 22, suffix := "", kind := .other, actor := "未标明", action := "第二十二条　本条例自2006年3月1日起施行", conditions := [], exceptions := [], consequence := "", refs := [], quoteHash := "583cce4581d4556af6d9a86638466098797868d3ebe3b3c0b30f474cb1959500", amounts := ["1", "2006", "3"], periods := ["1日", "2006年", "3月"], openConcepts := [] },
]

def faults : List Fault := [
]

def coveredArticles : List (Nat × String) := [
  (1, ""),
  (2, ""),
  (3, ""),
  (4, ""),
  (5, ""),
  (6, ""),
  (7, ""),
  (8, ""),
  (9, ""),
  (10, ""),
  (11, ""),
  (12, ""),
  (13, ""),
  (14, ""),
  (15, ""),
  (16, ""),
  (17, ""),
  (18, ""),
  (19, ""),
  (20, ""),
  (21, ""),
  (22, ""),
]

theorem norm_ordinals_contiguous : contiguousFromOne (norms.map Norm.ordinal) = true := by decide +kernel
theorem norms_key_valid : norms.all Norm.keyValid = true := by decide +kernel
theorem norm_refs_in_range : norms.all (fun n => n.refsInRange ChinaLaw.Data.ExternalAuditFf80818180e0a61301811e3e6c391f6f.document.articleCount) = true := by decide +kernel
theorem covered_articles_count : coveredArticles.length = ChinaLaw.Data.ExternalAuditFf80818180e0a61301811e3e6c391f6f.document.articleCount := by decide +kernel
theorem faults_valid : faults.all Fault.valid = true := by decide +kernel
theorem faults_all_review : faults.all Fault.isReview = true := by decide +kernel

end ChinaLaw.NormData.ExternalAuditFf80818180e0a61301811e3e6c391f6f
