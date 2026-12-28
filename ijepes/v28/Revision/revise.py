from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
import re,shutil
V=Path(__file__).resolve().parents[1]
old=V.parent/'v27'
title='Capacity planning of networked multi-energy microgrids with zonal risk limits for critical loads'
zh='考虑关键负荷分区风险限额的互联多能微电网容量规划'
E={0:title};C={0:zh}
def both(n,en,cn):E[n]=en;C[n]=cn
both(4,"Network-wide limits on unserved energy can leave individual microgrids exposed to critical load curtailment when interconnection capacity is limited. This paper develops a capacity planning model for networked multi-energy microgrids that constrains the conditional value-at-risk of unserved critical energy in each zone during outages. For a given investment, the model determines the minimum total risk allowance required to satisfy all zonal limits simultaneously. Comparing daily, fixed and priority-based allocations separates the effect of committing to one allocation across days from that of prescribing zonal shares. An electricity and heat balance bound guides the selection of operating periods in a column-and-constraint generation algorithm. In a three-microgrid system, the investment optimized under a network-wide limit of 2 kWh met that limit on all 359 planning days. A single allocation across those days required at least 3.581 kWh, even with freely chosen shares. Planning with priority-based limits increased the benchmark objective by 0.64% and reduced the number of days with local violations from eight to zero over 302 subsequent days under perfect foresight. On an eight-zone system derived from the IEEE 123-node feeder, both investments met the priority-based limits in the same 895 of 900 additional cases. Their local service margins diverged as a winter outage was extended.",
"联络线传输能力受限时，即使全网失供电量满足限额，个别微电网仍可能面临关键负荷削减。本文建立互联多能微电网容量规划模型，对故障条件下各区关键负荷失供电量的条件风险价值施加约束。给定投资方案，求取同时满足各区限额所需的最低总风险预算。通过比较逐日分配、跨日固定分配与预设优先份额三种方式，分别量化提前固定分配和指定分区份额带来的预算增量。利用电热平衡下界引导列与约束生成算法选择运行时段。在三个微电网组成的系统中，按全网2 kWh限额优化的投资方案在359个规划日均满足总量约束。若所有日期共用一套分区限额，即使允许自由选择份额，总预算也至少需要3.581 kWh。将分级限额纳入规划后，基准目标值增加0.64%，完全预知条件下后续302天的分区超限天数由8天降至0天。在基于IEEE 123节点馈线构建的八区系统中，两套投资在额外900例测试中通过相同的895例。延长一次冬季故障后，两者的分区供电裕度出现差异。")
both(5,'Keywords: Networked microgrids; multi-energy systems; capacity planning; critical loads; conditional value-at-risk; power system resilience','关键词　互联微电网；多能系统；容量规划；关键负荷；条件风险价值；电力系统韧性')
both(7,"The depth and duration of supply interruptions are central to the assessment of distribution system resilience [1, 2]. Networked microgrids can reduce both by transferring power from sites with spare generation to sites with critical demand [3, 4]. The extent of this support depends on the capacity and location of distributed resources [5, 6] and on the transfer paths available during an outage. If a fault isolates a microgrid, additional generation elsewhere on the network provides no support to its critical loads.",
"供电中断的程度和持续时间是评估配电系统韧性的两个重要维度[1, 2]。互联微电网可将富余电力输往关键负荷所在区域，减轻供电中断的影响并缩短中断时间[3, 4]。支援能力取决于分布式资源的容量和位置[5, 6]，也取决于故障期间仍可用的输电路径。故障一旦使某座微电网与邻站隔离，其他站点新增的发电容量便无法支援该站的关键负荷。")
both(8,"Electricity and heat coupling further restricts the supply available to critical loads. A fuel shortage reduces both the electrical output and the heat recovered from a combined heat and power (CHP) unit. Meeting the resulting heat deficit with a heat pump increases electricity demand precisely when local generation falls. A network-wide limit on unserved energy leaves the spatial distribution of this shortfall unspecified. Consequently, two investments that meet the same aggregate target may provide different levels of service at individual sites.",
"电热耦合进一步限制了可供关键负荷使用的电力。燃料短缺会同时降低热电联产（CHP）机组的发电量和余热回收量。若以热泵弥补供热缺口，本地发电量下降的同时用电需求还会增加。全网失供电量限额并未规定各区分别承担多少短缺。因此，满足同一总量目标的两套投资方案可能为各站提供不同水平的供电保障。")
both(9,"1.1. Resilience planning and critical load allocation","1.1　韧性规划与关键负荷保障")
both(10,"Research on multi-microgrid planning has incorporated peer-to-peer energy trading into investment decisions [7, 8] and coordinated the operation of multiple energy carriers under uncertainty [9]. Seydabadi et al. [10] jointly considered energy hub placement, distributed generation and network hardening in expansion planning. Nazari et al. [11] optimized load priorities to reduce energy not supplied during islanded operation. These decisions affect both the amount of energy available during an outage and the loads that receive it.",
"多微电网规划研究已将点对点能源交易纳入投资决策[7, 8]，并考虑不确定条件下多种能源的协同运行[9]。Seydabadi等[10]在扩建规划中联合考虑能源枢纽选址、分布式发电配置和网络加固。Nazari等[11]通过优化负荷优先级降低孤岛运行期间的失供电量。这些决策既影响故障期间的可用能量，也影响各类负荷获得供电的先后次序。")
both(11,"The distribution of outage losses also enters investment models through social vulnerability [12] and equity criteria [14]. At the operational level, fairness can influence preventive switching [13] and the allocation of restoration resources [15]. Restoration and proactive scheduling models [16–20] provide a means of evaluating the resulting investments under contingencies. For a planner setting local service limits, a further distinction matters. An allocation of unserved energy that is feasible on one day may conflict with the allocation required on another, even if the total loss remains within the same limit on both days.",
"社会脆弱性[12]和公平性准则[14]使停电损失的空间分布进入投资模型。在运行层面，公平性影响预防性开关操作[13]与恢复资源分配[15]。供电恢复和主动调度模型[16–20]可用于评估给定投资在故障下的供电能力。制定分区保障标准时还需考虑跨日一致性。即使两个日期的总损失都在同一限额内，满足其中一天所需的分配也可能无法满足另一天。")
both(12,"This distinction is especially important when a capacity model represents a year by a small set of operating periods. A period representative of annual energy consumption may omit a short interval in which local demand exceeds the combined output of generators, storage and surviving ties [21–27]. Benders decomposition [28–35] and column-and-constraint generation (C&CG) [36–40] allow a planning model to incorporate operating constraints as they become binding. For zonal service limits, the challenge is to identify the periods and locations that constrain the same investment as its capacities change.",
"用少量代表时段描述全年运行时，跨日一致性尤为重要。能够反映全年用能水平的代表时段，可能遗漏局部需求超过发电、储能和可用联络线合计供给能力的短时区间[21–27]。Benders分解[28–35]和列与约束生成（C&CG）方法[36–40]可在规划过程中逐步引入运行约束。施加分区限额后，需要随容量方案的变化，识别哪些时段、哪些区域会限制同一套投资方案的可行性。")
both(13,"Operating decisions can also shift the location of a deficit. Risk-constrained scheduling [41] and network reconfiguration [42] affect the reserves available at each site. Ghasemi et al. [43] coordinated electricity and heat exchanges in preparation for islanding. Rossmann et al. [44] selected investments to support dynamic microgrid formation, while Liu and Pan [45] optimized load restoration in networked microgrids. Weather and demand patterns further affect the duration for which a site can sustain its critical load [46, 47]. Table 1 relates these decisions to the assessment of local service.",
"运行决策也会改变短缺的位置。风险约束调度[41]和网络重构[42]影响各站可用的备用资源。Ghasemi等[43]通过协调电热交换为孤岛运行做准备。Rossmann等[44]选择支持微电网动态组网的投资方案，Liu和Pan[45]研究互联微电网的负荷恢复。天气和需求变化还会影响各站维持关键负荷供电的时间[46, 47]。表1归纳了这些决策与分区供电评估的关系。")
both(14,"Jointly changing equipment, dispatch and load priorities makes it difficult to attribute a local violation to a particular constraint. A dispatch that minimizes total loss may concentrate curtailment in one zone even when a different dispatch would satisfy every zone. Conversely, optimizing the allocation separately for each day can understate the capacity needed to honour fixed limits. We therefore hold the investment fixed, optimize dispatch under each allocation rule and measure the minimum total allowance that makes all zonal limits jointly feasible. We then incorporate those limits into the investment problem.",
"设备配置、调度与负荷优先级同时变化时，很难辨明分区超限的来源。使总损失最小的调度可能将削减集中在某一区域，而另一种调度可能使所有区域均达标。另一方面，若允许每天重新分配额度，规划模型就可能低估兑现固定限额所需的容量。因此，本文先固定投资，分别在各分配规则下优化调度，求出所有分区同时达标所需的最低总预算，再将分区限额纳入投资优化。")
both(15,'Table 1. Planning and operating decisions affecting the supply of critical loads.','表1　影响关键负荷供电的规划与运行决策。')
both(16,'1.2. Contributions','1.2　主要贡献')
both(17,"(1) We derive an ordering of four minimum risk budgets for a fixed investment. The budgets cover pooled risk, daily allocation, a common allocation across dates and prescribed priority shares. Their differences quantify the additional allowance required by each restriction. A minimax dispatch test identifies local violations that persist after redispatch.",
"（1）推导给定投资下四种最低风险预算的大小关系，依次对应全网总量约束、逐日分配、跨日共用分配和预设优先份额。相邻预算之差量化各项约束带来的额外需求。通过最小化最差分区风险比率，识别重新调度后仍无法消除的分区超限。")
both(18,"(2) We formulate a capacity planning model with zonal limits on the conditional value-at-risk (CVaR) of unserved critical energy given an outage. An interval bound on electricity and heat deficits accounts for the import capacity of surviving ties and the energy available from storage. We use this bound to select operating periods for C&CG and verify the final investment against the full candidate set.",
"（2）建立考虑分区限额的容量规划模型，约束故障条件下各区关键负荷失供电量的条件风险价值（CVaR）。根据时段内电热平衡、可用联络线的输入能力和储能可提供的能量推导短缺下界，以此引导C&CG选择运行时段，并在全部候选情景上核验最终投资。")
both(19,"(3) We compare pooled and zonal investments under identical service requirements in three interconnected microgrids and an eight-zone feeder model. Site-specific capacity additions and common pre-outage schedules isolate the effects of equipment location and storage preparation. Matched feeder disturbances and outage duration sweeps distinguish changes in the local service margin from changes in the number of violations.",
"（3）在三个互联微电网和八区馈线模型中，采用统一的供电要求比较按总量限额与分区限额规划的投资。通过单站增容与统一故障前调度分别分析设备位置和储能准备的影响。对馈线施加相同扰动并逐时延长故障，区分分区供电裕度变化与超限次数变化。")
both(203,'6.3. Effects of outage duration and pre-outage storage on local service','6.3　故障时长和故障前储能状态对分区供电的影响')
E[11]=E[11].replace("The distribution of outage losses also enters investment models through social vulnerability [12] and equity criteria [14]. At the operational level, fairness can influence preventive switching [13] and the allocation of restoration resources [15].","Recent studies account for the distribution of outage losses through social vulnerability in microgrid planning [12], fairness in preventive switching [13] and equity objectives in network expansion [14] and restoration [15].")
C[11]=C[11].replace("社会脆弱性[12]和公平性准则[14]使停电损失的空间分布进入投资模型。在运行层面，公平性影响预防性开关操作[13]与恢复资源分配[15]。","近年来，相关研究通过在微电网规划中引入社会脆弱性[12]、在预防性开关操作中考虑公平性[13]，以及在电网扩建[14]和供电恢复[15]中设置公平性目标，分析停电损失在用户间的分布。")
E[4]=E[4].replace("the conditional value-at-risk of unserved critical energy in each zone during outages","the conditional value-at-risk (CVaR) of unserved critical energy in each zone given an outage").replace("An electricity and heat balance bound guides the selection of operating periods in a column-and-constraint generation algorithm.","A lower bound derived from electricity and heat balances guides period selection in a column-and-constraint generation algorithm.").replace("Their local service margins diverged as a winter outage was extended.","In a separate winter stress test with linear dispatch, the pooled investment first violated a zonal limit at 39 h, whereas the priority-based investment met all zonal limits through 52 h.")
C[4]=C[4].replace("条件风险价值施加约束","条件风险价值（CVaR）施加约束").replace("延长一次冬季故障后，两者的分区供电裕度出现差异。","在另一项冬季故障时长压力试验中，线性调度下总量方案在39小时首次出现分区超限，分级方案到52小时仍满足各区限额。")
E[18]=E[18].replace('An interval bound on electricity and heat deficits accounts for','A lower bound on critical load curtailment over each interval follows from the electricity and heat balances. It accounts for')
E[14]=E[14].replace('can understate the capacity needed to honour fixed limits','can conceal violations of a fixed allocation')
C[14]=C[14].replace('规划模型就可能低估兑现固定限额所需的容量','就可能掩盖固定分配下的分区超限')
E[7]=E[7].replace('The depth and duration of supply interruptions','The magnitude and duration of supply interruptions')
def put(p,t):
 assert not p._p.xpath('.//m:oMath|.//w:drawing')
 prop=deepcopy(p.runs[0]._r.rPr) if p.runs else None
 p.clear();r=p.add_run(t)
 if prop is not None:r._r.insert(0,prop)
def save(d,rel,label):
 d.core_properties.title=label
 d.core_properties.subject='IJEPES | Networked multi-energy microgrids'
 d.core_properties.revision=28
 d.core_properties.last_modified_by=''
 d.save(V/rel)
for suffix,ed in [('',E),('_CN',C),('_Supplement',{1:title,380:'S34. Binding dates for the daily GRAD investment',384:'S35. Local CHP capacity required for compliance under equal limits'})]:
 d=Document(old/f'IJEPES_v27{suffix}.docx');p=d.paragraphs
 for k,t in ed.items():put(p[k],t)
 if suffix!='_Supplement':
  assert p[20].text.startswith('2')
  for i in (16,17,18):p[i].paragraph_format.keep_with_next=i==16
  print(suffix,len(p[4].text.split()),sum(len(x.text.split()) for x in p[7:20]))
 save(d,'IJEPES_v28'+suffix+'.docx',zh if suffix=='_CN' else ('Supplementary material – ' if suffix else '')+title)
high=['Zonal limits constrain the outage risk of unserved critical energy.',
      'A common allocation needs 3.581 kWh across 359 days versus 2 kWh with pooling.',
      'Electricity and heat balances guide the selection of critical periods.',
      'Priority-based planning reduces local violations from eight days to zero in replay.',
      'Both plans meet zonal limits in the same 895 of 900 additional feeder cases.']
assert max(map(len,high))<=85
for file in (old/'Ancillary').glob('*.docx'):
 d=Document(file);p=d.paragraphs;rel='Ancillary/'+file.name.replace('_v27','_v28')
 if 'Cover_Letter' in rel:
  put(p[1],f'Please consider our manuscript “{title}” for publication as a research article in the International Journal of Electrical Power & Energy Systems.')
  put(p[2],"A capacity plan can meet a network-wide limit on unserved energy yet leave too little generation at an isolated site. Our study quantifies how much additional risk allowance is required when each zone must retain the same limit across all planning days. We also determine whether redispatch alone can meet these limits before evaluating changes in capacity.")
  put(p[3],"In three interconnected electricity–heat microgrids, two operating days determine the minimum common allocation across 359 planning days. Incorporating local priorities into investment decisions eliminated eight days of violations in a 302-day replay under perfect foresight. On an eight-zone feeder, the two plans passed the same 895 of 900 additional cases, although equipment placement affected the duration of local service in a separate winter stress test.")
  put(p[4],"The study links distribution planning with the operation of coupled electricity and heat systems. It provides a method for comparing service requirements on a common risk basis and for selecting the operating periods that determine investment.")
 elif 'Highlights' in rel:
  for a,t in zip(p,high):put(a,t)
 else:
  shutil.copy2(file,V/rel);continue
 save(d,rel,title)
print('Highlights',list(map(len,high)))
