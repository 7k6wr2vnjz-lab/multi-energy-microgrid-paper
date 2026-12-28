"""Build from frozen v25 Word documents; data in results26.json."""
import os,json,sys,shutil,re,copy,docx
from pathlib import Path
from docx.shared import Pt,Cm,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.text.paragraph import Paragraph
A=Path('analysis26');F=Path('plots26');V=Path(os.environ['V']);S=Path(os.environ['S'])
title='When does aggregate adequacy mask local critical-load shortfalls in networked multi-energy microgrids?'
cn_title='互联多能微电网的总量保障何时会掩盖分区关键负荷缺口？'
def replace(p,t):
 old=next((r._r.rPr for r in p.runs if r._r.rPr is not None),None)
 p.clear();r=p.add_run(t)
 if old is not None:r._r.insert(0,copy.deepcopy(old))
 return p
def after(p,t):
 xml=OxmlElement('w:p');p._p.addnext(xml)
 if p._p.pPr is not None:xml.insert(0,copy.deepcopy(p._p.pPr))
 new=Paragraph(xml,p._parent);new.add_run(t);return replace(new,t)
def heading(p):
 p.paragraph_format.keep_with_next=True;p.paragraph_format.space_before=Pt(6);p.paragraph_format.space_after=Pt(4)
 for r in p.runs:r.font.bold=True;r.font.size=Pt(11)
def tableafter(d,p,rows):
 t=d.add_table(rows=len(rows),cols=len(rows[0]));t.alignment=WD_TABLE_ALIGNMENT.CENTER
 for i,row in enumerate(rows):
  for j,val in enumerate(row):
   c=t.cell(i,j);pr=c._tc.get_or_add_tcPr();el=OxmlElement('w:shd');el.set(qn('w:fill'),'17445D' if i==0 else ('EAF1F3' if i%2 else 'F8FAFB'));pr.append(el)
   x=c.paragraphs[0];x.paragraph_format.space_after=Pt(2);x.paragraph_format.space_before=Pt(2);x.paragraph_format.line_spacing=1.0
   r=x.add_run(str(val));r.font.name='Arial';r.font.size=Pt(8.2);r.font.bold=i==0;r.font.color.rgb=RGBColor.from_string('FFFFFF' if i==0 else '163543')
  t.rows[i]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
 t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'));p._p.addnext(t._tbl)
def image(d,p,name):
 old=p._p.xpath('.//a:blip')[0].get(qn('r:embed'));p.clear()
 d.part.drop_rel(old);p.add_run().add_picture(str(F/(name+'.png')),width=Cm(16.3));p.alignment=1
 p.paragraph_format.keep_with_next=True;p.paragraph_format.line_spacing=1.
def checkfiles(d,name):
 d.core_properties.title=d.paragraphs[0].text;d.core_properties.author='';d.core_properties.last_modified_by=''
 for p in d.paragraphs:
  if re.match(r'^(Fig\. |Table |图 |表 )',p.text):p.paragraph_format.keep_together=True
 d.save(V/(name+'.docx'))
def main(z,cn=False):
 d=docx.Document(S/'IJEPES_v25.docx');p=d.paragraphs
 en={
 0:title,4:z['abstract'],
 7:'A utility can meet its feeder-wide target for unserved energy and still be unable to supply a critical district. A dispatch record alone cannot establish whether the outage was avoidable. A different allocation of the same generation might have protected the district, possibly at the expense of another. The planning question is whether any one feasible dispatch can honour all local commitments together.',
 8:'We study this question in three interconnected electricity–heat microgrids and on an eight-zone feeder. We keep the assets fixed while varying the distribution of a common loss allowance. This separates the effect of the service contract from that of investment in individual locations.',
 11:'Studies of hub expansion [10] and load priority [11] link access to service. Social vulnerability can guide microgrid investment [12], fairness constraints can change proactive switching [13], and planners can trade cost against equity [14] or restoration risk [15]. For a utility with prescribed commitments, a separate question remains after investment and restoration options [16–20] have been specified. How much total loss would the contract have to allow if every zone were to comply?',
 12:'At fixed capacity we calculate four loss budgets in kWh. Starting from pooled risk, we first measure losses separately with allowances that can vary by date. Next we require one allocation for all dates. Finally we prescribe the shares. Each step tests a distinct restriction without changing the physical dispatch options.',
 14:'Switching and scheduling [41–43], investment in dynamic microgrids [44] and restoration [45] change the available assets. We fix these choices within each diagnostic test (Table 1). Since survival depends on weather and demand [46,47], we also vary the outage start and duration on matched profiles.',
 17:'(1) We derive a budget decomposition for joint local service and compute the smallest set of allowances that can be used across a finite set of dates. This tests whether changing priorities alone could remove a shortfall.',
 18:'(2) We compare local and remote capacity additions and test how the outcome changes when the operator must follow a common schedule before the interruption.',
 19:'(3) We separate the investment comparison from a duration stress test on an eight-zone feeder. An electricity–heat bound guides scenario selection, with full dispatch verification for the final investment.',
 51:'The dispatch minimizing total risk may differ from the one minimizing the worst local ratio. If even the latter fails, changing dispatch alone cannot satisfy the contract. An empty physical feasible set is recorded separately.',
 52:'Across dates, define four minimum budgets at fixed capacity. A covers pooled risk on every date. B lets local allowances change by date. C permits one common allocation chosen freely before operation. D prescribes the shares in advance. For positive shares, scaling the allowances by ρ divides the optimal normalized ratio by ρ. The worst date thus determines the required scale factor.',
 54:'Proposition 1a. A ≤ B ≤ C ≤ D. For each dispatch, subadditivity bounds pooled risk by the sum of local risks. Minimizing on each date and taking the maximum gives A ≤ B. A common vector is feasible for the daily allocation problem on every date, giving B ≤ C. Prescribed shares further restrict this vector, giving C ≤ D. Thus C − B isolates the effect of committing before the date is known, while D − C isolates the effect of fixed priorities. We minimize C over active dates and verify the resulting allowances on every other date (S42).',
 29:'Fig. 1. Three tests on the same pooled assets. (a) Minimum budget under pooling, a common freely chosen allocation and prescribed shares. The dashed line marks 2 kWh. (b) One minimum-sum common allocation in each sample. These are separate retrospective fits.',
 65:'Fig. 2. Electrical exchange and local conversion in the daily benchmark. The two CHP coefficients refer to the same fuel input. Electricity crosses a live tie, whereas heat must be supplied locally.',
 80:'The baseline lets dispatch anticipate the event. We also freeze the intact-grid schedule before onset and reoptimize the remaining hours. The low-battery-price case in S4 and the reference portfolios use different storage capacities and must be interpreted separately.',
 105:'For partial outages we credit only available imports and scale fuel inputs hour by hour. The resulting inequalities separate infeasible investments (Supplement A4.3–A4.4). We insert the full dispatch block of the selected period.',
 107:'Fig. 3. Dependence on preparation. Bars show the fraction of days exceeding the service limit and labels give counts. POOL and GRAD use graded limits. The low-cost battery case uses equal limits. Reserve floors use flat prices. See S43 for the common pre-outage history.',
 134:'We selected 100 evenly spaced window–disturbance pairs from 1,000 for investment. We then compared POOL and GRAD on the remaining 900, separating 90 previously examined pairs from 810 additional pairs. Weather hours can overlap. A separate duration experiment motivated by prolonged outages [59] applies type 3 severity to ten stressed profiles and varies onset on one profile (S40).',
 140:'The common-history experiment uses undisturbed demand and renewables before onset. From onset to day-end it applies the scenario multipliers. Before observing the interruption, all paths follow the same intact-grid schedule. We compare two tariffs and four battery reserve floors with full foresight on these same traces (Fig. 3).',
 142:'On 359 planning days, A and B both equalled 2 kWh. One set of allowances required 3.581 kWh even when its shares were free (Fig. 1). The 15 and 24 January constraints jointly determined the minimum. The graded shares required 6.487 kWh. Across 302 later days, POOL used at most 55.3% of the total allowance. Yet even optimal redispatch failed EQ on five days, PROP on six and GRAD on eight (Table 4 and Fig. 5). '+z['shares'],
 143:'All three zonal designs passed the four full-foresight replay tests. GRAD reached its own limit on 15 and 24 January 2019 during planning. Its largest replay ratio was only 0.007 (S34). '+z['prep'],
 144:p[144].text+' Jointly optimizing capacities and one common allocation gave 300.4207 CU, compared with 300.4209 CU for GRAD. Despite the small cost difference, the flexible design exceeded a prescribed graded limit on one planning day, with a worst ratio of 1.1634 (S42).',
 193:p[193].text+' In a separate two-event sensitivity, halving the annual battery capacity charge led POOL and GRAD to install 1,411 and 1,358 kWh of batteries. Neither lower fuel availability nor higher gas prices alone induced storage (S46).',
 155:'For the net-peak design, adding 0.482 kW of CHP fuel input at microgrid 2 cleared the ten replay failures. Up to 1.58 kW at either neighbour cleared none because the ties were open (Fig. 6). The local increment was selected after replay and missed three planning dates. Optimizing the single-site addition over the 359 planning dates gave 1.078 kW, set by 15 January 2019. The resulting plan passed both samples at 300.6667 CU, above the full-year optimum of 300.4590 CU (S35.2).',
 162:'All four investments met their own limits in the 100 planning events. Under graded limits, EQ failed twice, POOL and PROP once each, and GRAD never. The annual GRAD premium over POOL was USD 185.54, about 0.0066% of baseline cost. The two investment rankings were robust to tighter solver tolerances (S16).',
 172:'At 53 h the minimum total unserved energy of every plan exceeded 2,512.8 kWh. Reallocating that allowance could no longer recover compliance. '+z['held'],
 173:z['sweep'],
 179:'On the three-member, 358-candidate problem, all methods attained 300.4590 CU. Ranking reduced additions from 27 blocks to five. The bound selected 24 and 15 January before any exact dispatch call, leaving one complete scan.',
 196:z['ac'],
 199:'A change in trading [7], scheduling [8,9] or restoration [42,45] can shift losses. Before recommending new equipment, a planner can first optimize dispatch and then relax the prescribed shares. If free shares fit the existing total, relaxing the contract is a technical alternative. Whether such a change is acceptable depends on the priority assigned to the affected loads.',
 202:'Investment and restoration models can encode equity in different ways [12–15]. A minimum-sum allocation may grant almost no loss to one member and most of the budget to another. It measures technical flexibility and does not determine a socially preferred allocation.',
 205:'The duration sweep varies one disturbance while holding the profile fixed. It identifies when a local service intervention could matter. The paired replay asks how often the same distinction arises elsewhere in the constructed pool. These two experiments answer different questions.',
 209:'The disturbance pool has no calibrated probability law. Windows can overlap, and the ten duration profiles were selected for stress. The daily loads are scaled regional traces, heat is prescribed, and gas and heat congestion are omitted. The common schedule uses known intact-day forecasts and informed recourse after onset. It is a policy test rather than a real-time controller.',
 210:'The feeder is balanced and assumes continuous regulation. An AC voltage check with an unconstrained balancing injection cannot certify an executable island schedule. An implementation needs metered demand, discrete controls, phase-specific validation and explicit balancing reserves.',
 212:z['end'],
 213:'In the siting test, optimal redispatch could not compensate for open ties. A local addition sized on replay required more than twice as much fuel-input capacity to cover all planning dates. In operation, the value of storage also depended on the schedule followed before the outage.',
 214:'Planning studies should report the service contract, pre-outage information and test population alongside any claimed extension in outage survival.',
 218:'The accompanying replication files contain processed inputs, solver scripts, dispatch results and plotting code. The deposit link and distribution terms are pending author confirmation.',
 220:'[Author confirmation required before submission.]',
 222:'The authors used ChatGPT and Codex (OpenAI) to assist with manuscript drafting and revision, numerical implementation, testing and plotting scripts. Generative AI was also used in preparing some illustrations in earlier drafts. [Confirm retained figures, tools, caption disclosures and author review before submission.]'}
 if cn:
  en.update(chinese(z))
  en[29]='图1　同一总量方案在三个样本期内的最低预算及其分配。虚线表示2 kWh，各期分别拟合。'
  en[12]='固定容量，比较四种最低失供预算。先计算系统总风险，再分别计量各区风险并允许逐日分配额度，随后要求各日共用一套分配，最后规定优先份额。各步均保持物理调度条件不变。'
  en[107]='图3　不同故障前准备方式下的超限比例与天数。POOL、GRAD 采用分级限额，低价电池方案采用均等限额。设置储备下限时电价持平，见 S43。'
  en[144]+=' 联合优化容量和一套共用额度得300.4207 CU，GRAD 为300.4209 CU。尽管成本很接近，前者仍有一个规划日超过规定的分级限额，最坏比率为1.1634（S42）。'
  en[193]+=' 在独立的双事件敏感性试验中，电池年化容量费减半后，POOL、GRAD 分别配置1411及1358 kWh电池。单独降低燃料可用量或提高气价均未引入储能（S46）。'
  en[52]='固定容量，记 A 为所有日期所需的最低总量预算，B 允许逐日改变分区额度，C 在全部日期共用一套自由选择的额度，D 预先规定分配比例。正额度同时放大ρ倍时最优比率缩小到原来的1/ρ，最坏日期决定所需的放大系数。'
  en[54]='命题1a　A≤B≤C≤D。由次可加性，先对逐日调度取最小，再对各日取最大，得 A≤B。跨日向量须在每一日可行，故 B≤C。预设份额进一步限制选择，故 C≤D。C−B 为提前承诺带来的额外预算，D−C 则来自规定的优先份额。算法与证明见 S42。'
  en[142]='规划期 A 和 B 均为2 kWh，而 C 为3.581 kWh，D 为6.487 kWh。1月15日与24日共同决定 C。'+en[142]
 en[140]+= (' 主图1至3与图形摘要使用 Matplotlib 3.11.2 绘制。OpenAI Codex（GPT-6）辅助编写分析、核验与绘图代码，数值图读取归档结果。' if cn else ' Figures 1–3 and the graphical abstract were rendered with Matplotlib 3.11.2. OpenAI Codex (GPT-6) assisted in writing the analysis, verification and plotting scripts. Numerical plots read the archived results directly.')
 en[65]+= (' 示意图由 OpenAI Codex（GPT-6）辅助编写的 Matplotlib 代码绘制。' if cn else ' OpenAI Codex (GPT-6) assisted with the Matplotlib code for this schematic.')
 if 'hind' in z:
  en[172]+= ('原先检验的90个组合中，两方案均仅有一次总量超限。' if cn else ' In the 90 previously examined pairs, both plans failed the total limit once, on the same pair (S18).')
  en[172]+=('' if cn else ' ')+z['cnhind' if cn else 'hind']
  en[205]=z['cninterpret' if cn else 'interpret']+(' 在两套方案均物理可行的896对中，分级投资降低最坏分区比率27次，升高16次，其余853次差值在容差内。' if cn else ' Of the 896 pairs with feasible dispatch for both plans, the graded investment lowered the worst local ratio in 27, raised it in 16 and left it within tolerance in 853.')
  en[214]=('馈线两种投资在900对事件中恰有相同的5对未通过。' if cn else 'The two feeder investments failed on the same five of 900 pairs. ')+en[214]
 for j in (1,2,3):d.tables[5].cell(3,j).text='8*'
 d.tables[5].cell(3,5).text='供热不足' if cn else 'Heat deficit'
 en[175]=en.get(175,p[175].text).replace('Values are the first duration at which the ratio exceeds 1 + 5 × 10⁻⁶.', 'For physically feasible dispatch, the first ratio above 1.000005 defines failure.') + (  ' * 第8小时起供热不足。' if cn else ' * Heat infeasibility begins at 8 h, before an electrical threshold can be identified (S45).')
 for n,doi in [(251,'10.1007/BF01386316'),(256,'10.1287/opre.29.3.464')]:p[n].add_run(' https://doi.org/'+doi)

 for i,t in en.items():replace(p[i],t)
 d.tables[0].cell(-1,1).text='Allocation across dates at fixed capacity'
 d.tables[0].cell(-1,2).text='Compare optimal redispatch under the same total budget and isolate the cost of a common allocation'
 d.tables[0].cell(3,1).text='Social vulnerability and investment in generators and ties'
 d.tables[0].cell(4,1).text='Switching before disruption and restoration under risk'
 before=p[106].insert_paragraph_before('我们还在固定投资下比较故障前的调度策略，检验完美预知的影响（图3，S43）。' if cn else 'We then keep the investment fixed and assess how pre-interruption operating policies change compliance relative to perfect foresight (Fig. 3 and S43).')
 before.paragraph_format.keep_with_next=True
 for j,i in enumerate([28,64,106],1):image(d,p[i],f'Figure_{j:02}')
 for i in [20,21]:p[i]._p.getparent().remove(p[i]._p)
 f=after(p[218],'经费来源' if cn else 'Funding');heading(f);after(f,'［待作者确认］' if cn else '[To be confirmed by the authors.]')
 for i in [15,127,136,145,151,174,180]:p[i].paragraph_format.keep_with_next=True
 if cn:
  for par in d.paragraphs[:220]:
   for r in par.runs:
    fonts=r._r.get_or_add_rPr().rFonts
    if fonts is not None:fonts.set(qn('w:eastAsia'),'Songti SC')
  checkfiles(d,'IJEPES_v26_CN')
 else:
  checkfiles(d,'IJEPES_v26')
  caps=[p[i].text for i in [29,65,107,131,148,157,166,171,186,191]]
  ancillary(z,caps)
def chinese(z):
 s="""0 互联多能微电网的总量保障何时会掩盖分区关键负荷缺口？
3 摘要
4 {cnabstract}
5 关键词　微电网；韧性规划；关键负荷；条件风险价值；容量选址；配电网
6 1　引言
7 配电网的总失供电量达标时，关键负荷所在区域仍可能缺电。仅凭一次调度记录，规划人员无法判断缺电能否避免。某个区域可能在改变供能分配后恢复，但其他区域也可能因此失守。需要检验的是，现有设备能否通过同一套可行调度同时满足各区承诺。
8 本文以三个电热微电网和一条划分为八区的馈线为例。固定设备容量和位置，改变同一总失供预算的分配方式，可以将服务规则的影响与选址效应分开。
9 1.1　容量规划中的局部服务
10 韧性指标通常反映中断程度与持续时间[1,2]。相邻微电网的备用电源只有在联络线可用时才能支援本地[3,4]。燃气约束同时压低热电联产（CHP）机组的电、热出力，电供热又会占用剩余电力。因此，设备布局[5,6]、交易[7]和极端条件下的调度规则[8,9]共同决定关键负荷可获得的供给。
11 网络扩建[10]和负荷优先级[11]会改变服务分配。已有工作将社会脆弱性纳入微电网投资[12]，将公平性纳入预防性切负荷[13]、配网扩建[14]和恢复决策[15]。给定投资与恢复选项[16–20]后，仍需判断各区同时达标至少需要多少失供预算。
12 对同一投资，本文比较系统风险最小值、允许自由分配时各区风险和的最小值，以及按规定份额履约的最小总预算。三者的差值可分别量化分区计量和固定份额带来的额外预算，单位为 kWh。
13 代表日可能遗漏决定局部容量的短缺时段[21–27]。Benders 分解[28–35]和列与约束生成（C&CG）[36–40]可随投资更新识别关键时段。本文用电热平衡下界选择候选日期，并对最终投资逐一精确检查。
14 开关重构与调度[41–43]、动态微电网投资[44]和恢复措施[45]会改变资源可达性。诊断中将这些条件固定（表1），再依据负荷和天气对服务时长的影响[46,47]，改变中断起点与持续时间。
15 表1　代表性研究及其对局部服务的处理。
16 1.2　主要贡献
17 （1）推导同时保障各区的预算分解，并计算在一组日期上通用的最小总额度，检验调整份额能否弥补缺口。
18 （2）比较本地与相邻区域增容，检验故障前统一调度对投资效果的影响。
19 （3）在八区馈线上分别开展投资对比和时长压力试验。电热下界用于选取场景，最终投资通过逐场景精确调度验证。
22 2　风险与局部服务标准
23 2.1　中断条件下的风险
24 对成员 i、日期 d 和场景 s，按一小时时步累加关键负荷失供电量。D 包含所有至少中断一小时的场景。事件概率 p 用于将原概率 π 换算为条件权重 w，符号见补充材料 A1。
26 对非负损失 X，条件风险价值 CVaR 表示最差的 1−α 概率质量上的平均损失，分位点处可按比例取值[48,49]。
29 图1　总量规划方案的最低预算。左图为分级标准下失守的八个回放日，虚线为 2 kWh。右图将规定额度与全部302天共用的一个最小和分配作事后比较。
30 命题1　若 p 为正且中断事件集之外的损失为零，则条件置信水平 α 对应以下无条件置信水平。
32 若故障概率不大于尾部概率质量，在固定置信水平下还成立下式。
34 证明　对任一非负阈值，无条件期望超额等于相应条件期望超额的 p 倍。将 1−β=p(1−α) 代入式（2），两种目标在每个阈值处均相等。式（4）中全部正损失均落在尾部，余下概率质量以零损失补足。
35 p=0.06 时，条件置信水平0.90对应无条件水平0.994。两者都取0.90会稀释中断风险。
36 2.2　固定容量下的联合可行性
37 总预算 ε 均分给 n 个成员。在同一条件分布下，利用单调性、正齐次性和次可加性[50]，可由局部约束推出总体上界。式（5）按三个成员表示。
39 反向推断未必成立。固定容量 K，允许在日内全部故障场景上进行联合调度。最小可达最坏成员风险定义如下。
41 物理可行域为空时风险记为无穷大。否则，各区等额上限同时可达当且仅当 M ≤ ε/n。
42 在完全相同的可行域内最小化系统总损失风险，得到总体可行性指标。
44 2.3　固定总预算的分配
45 按参考关键功率与正的损失乘数分配 ε。日模型采用各成员规划期峰值的60%，馈线采用分区额定负荷的60%。乘数越小，单位参考功率允许的失供越少。
47 单位参考功率对应的额度与乘数成正比。等额和按负荷比例分配分别作为对照。
48 对不等的正额度，将联合风险归一化。
50 由次可加性，总量最优比率不高于分区最优比率。前者不超过1而后者超过1时，局部失效被总量指标掩盖。确定性馈线事件直接采用关键负荷失供电量。
51 两个最优值可以对应不同调度。若最优分区调度仍无法达标，则单靠重新调度无法解决。物理不可行单列。
52 所有额度同步放大时，最优比率按相同比例缩小，故可反求给定份额下的最低总预算，再与自由分配比较（图1）。
54 令 a、c 分别为总量和固定份额下的最低预算。对单日，令 b 为联合调度下各区风险之和的最小值。次可加性给出 a≤b。对任意调度，各区风险与其份额之比的份额加权均值等于风险和，且不大于最大比率，取最小值得 b≤c。因此 b−a 量化分别计量的额外预算，c−b 量化固定份额带来的额外预算。确定性损失满足 a=b。跨日共用一套额度的推广见 S42。
55 3　容量与调度模型
56 3.1　电热平衡与交换
57 每个成员可配置 CHP、燃气锅炉、热泵、电池与储热。转换设备按输入功率定容，储能按能量定容。日模型采用无损双向联络线。
58 f、g 表示 CHP 和锅炉的燃料输入，h 为热泵用电，r 为可再生能源利用量，b 为购电量，q 为净输入。L 和 H 为电、热需求。
63 电网与联络线状态决定进口和交换上限。每个成员购电上限20 kW，每条可用联络线双向上限4 kW。关键与普通负荷分别占60%和40%，热需求须满足。
65 图2　日模型中的联络关系与局部转换。CHP 的两个系数对应同一燃料输入。电力可跨区交换，供热限于本地。
66 3.2　储能动态与备用
67 S 为小时末能量，B 为容量。充放效率各0.95，功率上限为每小时0.5B。日模型首末状态各为50%，连续模型仅在整个窗口的首末固定状态。
70 锚定日未用的 CHP 出力和电池可放电功率须覆盖10%的关键负荷。电池必须从小时末状态持续提供1小时备用。
73 3.3　投资目标与服务约束
74 日模型计一次容量成本和2019年10月1日的运行成本，单位为 CU。燃气单价0.32，关键及普通失供惩罚分别为30和2，充放电热吞吐和弃热分别为0.015和0.01 CU/kWh。期望和尾部成本权重为0.98、0.02。
78 锚定日可行域包括设备、正常运行、四种中断、备用、服务和分成员排放约束。燃气与购电排放因子分别为0.202和0.92 kg/kWh。其余日期只增加中断调度和服务条件。
79 式（20）为三成员均分情形。其他分区规则要求式（9）不超过1，总量规则则约束总体最优值。
80 基准允许预知故障。补充实验冻结故障前正常调度，只在故障后重新求解。S4低电池价格方案和常规方案的储能配置不同，分别解释。
81 3.4　馈线输电与成本
82 采用平衡径向模型[51]。正反向有功分别用非负变量表示，Q 为有符号无功，η 表示支路损耗比例。
84 式（21）约束电压平方在0.95²至1.05²之间。四条可调支路的连续增量为±0.20。断线时移除电压关系并将潮流置零。各连通分量设电压参考，无功需求随已供负荷变化。CHP 每小时爬坡不超过额定输入的一半。
85 年成本包括年化投资、固定费用及一个正常72小时窗口的运行费用乘以365/3。按压力指标选择居中窗口，故障只限制容量。四个基准组合均只安装 CHP。S29 另以四季窗口比较。
86 4　规划时段筛选
87 4.1　区域可达能量
88 对场景 s 的连续 h 小时间隔 I 和非空成员子集 A，设备容量在 A 内求和。Q 表示经存活边界进入的最大能量，内部交换抵消。
91 由能量平衡，电池净放电不超过0.95×0.8B=0.76B，同时受功率上限0.5hB限制，应取两者较小值。
92 忽略普通负荷和热泵耗电得到纯电缺口 E。将热平衡除以热泵性能系数后代入，得到耦合缺口 T。
95 一单位 CHP 燃料可直接发电0.35，并替代0.45/3单位热泵用电，故耦合式系数为0.50。两类缺口取最大值，避免重复计量。
97 命题2　日模型的区间下界 B 不超过式（6）的最小可行最坏成员风险 M。
98 证明　对成员和时段求和，放宽供给上限、忽略普通及热泵用电得到式（24）。代入热平衡并放宽弃热得到式（25）。跨缺口与时段取最大值仍给出下界。
99 任一可行调度的场景缺口均不大于成员关键损失之和。由 CVaR 单调性和次可加性[50]，按成员数或额度和归一化后，再对成员集合取最大、对调度取最小即得结论。
100 非等额情形用受影响子集的合计额度归一化。
102 由逐场景能量下界及风险性质得
104 对子集取最大、对调度取最小即得归一化下界。馈线使用相交区域的额度之和。总量规则检查全系统。
105 部分故障只计可用进口和逐时可用燃料。选出的日期以完整调度块加入主问题，推导见 A4。
108 4.2　场景块选择与终止
109 算法1　基于电热能量平衡的有限场景 C&CG
110 输入为锚定日模型、候选集、服务额度、子集、可用率、容差及精确检查顺序。输出为有限集最优容量与目标值或不可行结论。
111 （1）初始化空活动集，预计算各候选日期与子集的区间净需求。
112 （2）求解受限主问题。不可行则终止，否则对未加入日期计算解析下界。
113 （3）若下界违反超出容差，加入超限最大的候选，返回第2步。
114 （4）否则按序精确求解，发现不可行或超限即加入该候选并返回第2步。
115 （5）全部通过后返回投资与目标值。另行独立审计并分开报告求解次数。
116 m 个子集、T 个时段和 s 个场景至多检查 msT(T+1)/2 个区间。按长度预处理可减少重复计算。每次失败加入不同场景，最终全量通过时受限主问题下界可达。
117 4.3　由三小时分辨率转向逐时规划
118 在可用率和费用系数不变的三小时段内，功率和电压平方取均值仍满足线性约束。能量平衡求和保留时段端点。相邻时段对应时刻间隔三小时，故爬坡上限为3R。
120 命题3　在上述聚合条件下，同一有限事件集的三小时最优成本不高于逐时最优成本。逐时受限主问题的解若通过全部逐时事件检查，即达到逐时全模型最优。
121 证明　聚合保持目标值，故粗分辨率提供下界。逐时受限主问题也提供下界。所有逐时事件可行即达到该界。每次新增不同失败事件，故有限终止。
122 5　算例研究
123 5.1　实验设置
124 采用德国—卢森堡、西班牙和法国的逐时数据[52,53]，按2019年10月1日将平均负荷缩放至6、7、8 kW，光伏峰值为9、7、5 kW，风电峰值为2、2.5、3 kW。固定尺度用于359个规划日和302个回放日。平均热负荷为5.41、6.01、6.61 kW。
125 2020年7月7日17时法国原始值158,000 MW超过相邻两小时的两倍。用邻时均值48,046.5 MW替代，与 RTE 的49,353 MW相近[54]。该点导致原全年方案唯一一次回放失败。规划数据未改。
126 日模型的四种中断共用2 kWh预算。原日模型的扰动乘数作用全天，馈线只作用于中断期。分时购电价为0.45至1.00 CU/kWh。
127 表2　日模型及馈线故障情景。
128 日模型含起止小时，馈线不含结束小时。隔离场景全部成员联络线断开。
129 IEEE 123节点衍生网络[55–58]含123个节点、122条支路，85个负荷节点共3490 kW，按0.72 h得到2512.8 kWh总预算。按负荷加权图距离选择八个枢纽，负荷归属最近枢纽。
131 图4　馈线拓扑和分区额度。
132 电力需求按额定功率缩放，可再生出力上限按额定值40%与归一化曲线计算。热需求采用季节系数及相同扰动乘数。
134 从1000个组合中等距取100个用于投资，其余900个分为已审计90个和新增810个。不同窗口可能共享天气小时。另对十条高压力曲线和五种起点开展持续时间试验[59]。
135 CHP 单价按2900美元/电千瓦换算为1015美元/输入千瓦[60]。电池磨损为0.03359美元/kWh[61]，电、气单价分别为0.1275和0.03317美元/kWh[62,63]。计双向吞吐[64]，折现率6%。
136 表3　容量和费用假设。
137 转换器按输入功率计量。日模型容量费用只计一次，馈线采用年化投资和固定运维费用。
138 POOL 限制总量，EQ 均分，PROP 按参考关键负荷分配，GRAD 使用循环的0.50、0.75、1.00乘数。各项对照保持总预算相同。
139 馈线分配先最小化最坏区比率，再将其控制在最优值上方10⁻⁷以内并最小化总失供电量。求解采用 SciPy/HiGHS。绝对容差为10⁻⁶ kWh，归一化判据容差为5×10⁻⁶。
140 统一历史实验在故障前使用正常曲线，故障起点至日末应用场景乘数。故障前沿用同一正常调度，比较两种电价、四档储能下限及相同曲线下的完全预知。
141 5.2　不同服务规则下的局部失效
142 总量方案在302天内最多使用55.3%的总额度。即使重新调度，EQ、PROP、GRAD 仍分别失守5、6、8天。{cnshares}
143 三个分区方案在完全预知回放的四种规则下均通过。GRAD 在规划期的2019年1月15日和24日达到上限。{cnprep}
144 统一分级约束下，EQ 最多用到分区额度的67.6%，费用高于 GRAD。后者较 POOL 高0.641%。
145 表4　投资与统一分级标准结果。
146 日模型以302天回放计，馈线以100个规划事件计。馈线基准只安装 CHP。
148 图5　修正后的回放与规划方案比较。
149 5.3　时段、选址与燃气供应
150 等额规则下，十月方案失守102天，峰值双日方案失守13天，净峰双日方案虽总量达标，仍有10天局部失效。
151 表5　时段和燃气条件对302天回放的影响。
152 十月和全年方案分别在相应时间窗内精确验证，峰值和净峰方案各加入两天。
153 全年方案只新增两天，成本较净峰方案增加1.6283 CU，全部达标。
154 2020年1月22日隔离场景中第2区短缺1.957 kWh。条件概率为1/15，占最差10%尾部的三分之二，贡献约1.304 kWh。
155 本地 CHP 增加0.482 kW燃料输入可事后解决十次失败，邻区增加至1.58 kW仍无效。该增量遗漏三个规划日。359天最小本地增量为1.078 kW，决定日期为2019年1月15日。两组日期均通过，目标值300.6667 CU，高于全年最优300.4590 CU。
157 图6　等额规则下的 CHP 选址与燃料条件。
158 故障时燃气受限20%使电热供给同时减少，全年方案失守128天。提前考虑限气使 CHP 由52.153增至65.119 kW，目标值增加7.72%，回放全部通过[65]。
159 5.4　馈线投资与服务
160 三小时 PROP 方案逐时核验通过99个事件。事件19中第8区第57小时热需求91.894 kW，高于91.419 kW供热上限。
161 逐时重优化将第8区 CHP 从338.590提升至340.347 kW，总输入仅增加0.57 kW，年费增加65.60美元，100个事件全部通过。
162 四套方案在100个规划事件上均满足自身标准。统一分级标准下 EQ 失败两次，POOL、PROP 各一次，GRAD 零次。GRAD 年增费185.54美元，约0.0066%。
163 第4区等额额度314.10 kWh，为分级额度98.17 kWh的3.2倍。事件19中 POOL、PROP 和 GRAD 在该区分别损失116.96、129.60和98.17 kWh。
164 从 PROP 改为 GRAD 后，第1、4、7区分别增加47.83、7.91、18.77 kW。其他区减少容量后净增仅0.75 kW。
166 图7　CHP 选址和关键负荷损失。
167 事件19中 GRAD 比 POOL 在第4区多供18.79 kWh。仅计该区，若年发生 f 次，收支平衡价值约为9.87/f 美元/kWh。实际频率与其他区域损益仍待确定[66–68]。
168 5.5　局部及总体失效时点
169 在1月9日曲线下，POOL 的分级比率由38小时的0.987升至39小时的1.072。39至52小时内总量达标但分区失守。GRAD 在52小时仍达标。
171 图8　同一曲线下的持续时间试验和48小时跨规则检验。
172 53小时处所有方案最小总失供电量均超过2512.8 kWh。{cnheld}
173 {cnsweep}
174 表6　高压力曲线与起始时刻下的首次失效时长。
175 分区和总量最优比率高于1.000005判定超限，物理不可行另列。起点和时长均以小时计。
176 5.6　调度块选择与投资复核
177 顺序法选首个违规日期，排序法按16至21时的压力净需求降序。下界法在更新设备后重算筛选条件，无解析超限时按顺序精确检查。
178 24天案例采用各月代表日和极端日。三轮串行计算轮换算法顺序，最终审计另计。
179 三成员358个候选日下，各方法均得300.4590 CU。排序将场景块从27减至5，下界选出1月24日和15日，随后完整扫描一遍。
180 表7　相同验证标准下的日模型投资。
181 检查次数为分离阶段的精确调度次数，时间报告三次运行的中位数和范围。
182 相对排序法，筛选节省8.4%的调用和19.0%的中位时间。下界更新耗时0.007秒。
183 五成员案例两种方法均只加一块，耗时由1.42升至1.45秒。20成员径向网络的整体模型和引导主问题同得1972.0627 CU。
184 十月方案102次违规中下界发现101次。遗漏源于过高估计初始储量及同时可达的进口。馈线三个存在违规的组合分别识别2/4、7/18、3/16次，仍需精确验证。
186 图9　能量下界与计算量。
187 5.7　服务标准与价格敏感性
188 总额从1增至3 kWh时，五个分级方案的目标由302.0951降至299.0781 CU，统一回放均达标。
189 九种优先权设置的目标波动为0.0119 CU。第一区乘数由1降至0.1时，电池由0.901增至1.478 kWh。
191 图10　各日模型方案的服务裕度。
192 燃气系数减半时总量方案局部失效由8降至5天，电价减半则增至10天。GRAD 在四项价格测试中均通过。
193 四季加权使固定方案费用均减少138.42美元，价差不变。资本按2024年价格重计时价差为249.84美元，两事件重优化后为206.99美元[69]。
194 5.8　逐时电压与平衡裕度
195 对事件19、22和11，固定最优分级比率及总损失后最小化总潮流，并做平衡交流潮流回放。原线性边界下事件19的 POOL 有203个节点小时越限，最大偏差0.000034标幺。
196 {cnac}
197 6　讨论
198 6.1　重新调度的边界
199 交易[7]、调度[8,9]及恢复[42,45]可改变失供位置。增容前应先优化调度，再检验能否放宽份额。如果自由分配可行，调整承诺是一项技术选择，但仍需判断关键负荷优先级是否允许。
200 最大损失日与最大增容需求日分别为1月22日和11月19日，说明两种压力指标并不等同。
201 6.2　服务额度配置
202 规划和恢复中公平性定义各异[12–15]。最小和分配可能几乎不给某一成员留下失供额度，不能据此推断社会偏好。
203 同一曲线下48小时中断时，GRAD 满足分级标准却不满足等额标准。同等能量对两倍负荷只相当于一半停电时间。
204 6.3　规划含义与验证
205 固定曲线的时长扫描检验何时需要局部干预，配对回放检验该现象在其他组合中出现多少次。两个问题应分别回答。
206 基准馈线未装储能。另设储能的算例中，连续跨日状态在2和4 kWh/kW下分别减少23.5%和54.5%的关键失供，预知中断可提前充电。
207 日模型只表达相对激励。四季加权保持固定方案的价差，精确年度误差仍需全年逐时核算。
208 6.4　局限性
209 所构造的情景没有校准发生概率。窗口可重叠，十条曲线经过压力筛选。区域负荷按比例缩放，热需求预设，未考虑气热网拥塞。统一调度实验仍已知正常预测和故障后信息。
210 馈线采用平衡模型和连续调压。无约束平衡注入下的电压校验无法保证孤岛调度可执行。部署仍需实测负荷、离散控制、逐相核验和明确备用。
211 7　结论
212 {cnend}
213 固定邻区设备无法跨断线支援。按全部规划日确定的本地补强容量超过回放事后增量的两倍。储能效用也取决于中断前的准备。
214 评价时应同时披露服务规则、故障前信息和样本构成。
215 作者贡献
217 数据可用性
218 复现包含处理后输入、求解脚本和结果。存储链接和再分发条款待核准。
219 利益冲突
220 ［待作者确认］
221 生成式人工智能使用声明
222 使用 ChatGPT 和 Codex 辅助起草、修订、数值实现、测试和绘图脚本。早期稿件中个别插图使用过生成式人工智能。最终保留图号、工具和作者核准情况待确认。
223 参考文献"""
 return {int(x.split(' ',1)[0]):x.split(' ',1)[1].format(**z) for x in s.splitlines()}
def supplement(z):
 d=docx.Document(S/'IJEPES_v25_Supplement.docx');p=d.paragraphs
 replace(p[1],title)
 replace(p[16],'A1–A5 specify the models. S1–S14 retain historical inputs. See S15 for the load correction, S31–S39 for matched comparisons and S40–S46 for the extended audit, budget decomposition and operational tests.')
 replace(p[395],'Table S35c evaluates four fixed candidates, with increments rounded in the labels. To establish minimality, fix all but the CHP input rating at microgrid 2 of the net-peak plan. Minimize that rating separately for each of the 359 dates. The anchor block retains reserve and emissions constraints. Any common addition is bounded below by the largest daily optimum, 1.077879984 kW on 15 January 2019. Substituting that increment in every block yields a maximum member risk of 0.666666667 kWh during planning and 0.182614 kWh on replay. Thus the bound is attained for this restricted siting decision. The corresponding anchor objective is 300.666659 CU. This conclusion requires no monotonicity assumption on other capacities.')
 replace(p[419],'We ranked 100 feeder start dates by the three-member sum of 0.66L − 0.25R over hours 16–21 of the first day. The ten highest-scoring dates receive a type 3 interruption at hour 3. On 9 January we also use hours 0, 6, 12 and 18. During the interruption demand increases by 15%, renewables fall to 25%, gas availability falls to 60%, the grid disconnects and the first inter-zone tie opens. The profile index identifies the date only. Both capacities and underlying weather traces remain fixed. Each horizon ends at the smaller of 66 h and 72 h minus onset. S45 gives the independent duration checks.')
 replace(p[423],'The entries in Tables S40a–b are the original threshold searches over durations of 12 h or longer. A right-censored value denotes no failure through the specified endpoint. The entry ≤12 for 23 January records a physical heat shortage at 12 h, separate from the electrical test. Zone 8 needs 92.1261 kW of heat at hour 10. Its upper bound is 0.45 × 0.60 × 340.3466 = 91.8936 kW for both portfolios. In contrast, event 233 of S18 starts at hour 24. It is a different interruption on the same calendar profile.')
 replace(p[425],'The 39–52 h interval applies to a single start and profile. A later start moves the outage relative to the peaks and can change both thresholds. The entries in the original archives multi_events.csv and multi_onsets.csv are checked against the additional records described in S45.')
 replace(p[427],'The v26 replication kit uses the unchanged v25 inputs and separate analysis26 outputs. START_HERE_v26.md maps scripts to results. Historical scripts and records retain their original identifiers. The build requires the pinned software environment, the two v25 Word sources for manuscript generation and the archived numerical inputs for the experiments. Numerical validation must precede editing of reported values.')
 for n,doi in [(452,'10.1007/BF01386316'),(457,'10.1287/opre.29.3.464')]:p[n].add_run(' https://doi.org/'+doi)
 anchor=p[428]
 def para(s,h=False):
  x=anchor.insert_paragraph_before(s);x.paragraph_format.space_after=Pt(5);x.paragraph_format.line_spacing=1.12
  for r in x.runs:r.font.name='Times New Roman';r.font.size=Pt(10)
  if h:heading(x)
  return x
 def table(s,data):
  a=para(s);a.paragraph_format.keep_with_next=True;tableafter(d,a,data)
 para('S42. Separating risk aggregation, date dependence and specified shares',True)
 para('For a fixed investment K, let Xd be the nonempty physical dispatch set on date d. For x in Xd let ri(x) be the conditional CVaR of member i’s critical loss and rΣ(x) the CVaR of the sum. All members use the same probability law and tail level. Write wi > 0 for prescribed shares summing to one. Each date admits its own dispatch, with no storage coupling across dates.')
 para('Proposition S1. The following four minimum total budgets are ordered A ≤ B ≤ C ≤ D. They are expressed in kWh and refer to the same finite set of dates.')
 for s in ['A = max over d of min over x in Xd of rΣ(x).','B = max over d of min over x in Xd of Σᵢ ri(x).','C = min Σᵢ bi subject to b ≥ 0 and, on every date d, existence of xd in Xd with ri(xd) ≤ bi for all i.','D = max over d of min over x in Xd of max over i of ri(x)/wi.']:
  para(s)
 para('Proof. Subadditivity holds for each dispatch and gives A ≤ B after minimization and maximization. On each date a feasible common vector b bounds the sum of risks by Σᵢ bi, hence B ≤ C. Setting bi = wi D gives one feasible vector on every date, hence C ≤ D. Finite linear recourse with bounded losses attains these optima. A positive B − A reflects the separate measurement of tail risk. C − B isolates the cost of keeping allowances unchanged across dates. D − C measures the remaining cost of prescribing their shares. The intermediate vector can have zero entries. It is a feasibility benchmark and does not encode an acceptable priority policy.')
 para('Computation. The restricted problem minimizes the sum of the common allowances over active dates. For each omitted date we minimize a nonnegative scalar slack added to all allowances. A slack above 10⁻⁶ kWh adds the date with the largest excess. The restricted optimum is a lower bound. When all dates pass, the vector supplies the matching upper bound within tolerance. An unsuccessful iteration adds a distinct date. The investment is unchanged, and the calculation evaluates service only, without repricing assets.')
 table('Table S42. Required budgets by sample. Common vectors are optimized separately for each sample.',z['budtable'])
 para('For POOL, 24 January alone permits a total of 2 kWh. Its candidate vector leaves 15 January short by 1.81685 kWh in the uniform-slack check. Using both dates gives (0.30416, 1.81685, 1.46027) kWh and passes every planning date. The latter vector provides an upper bound of 3.58128 kWh, matching the two-date lower bound. In contrast, on the 302 later days a single vector (0, 1.10680, 0) kWh suffices after rounding. It is derived retrospectively. The planning and replay minima must not be interchanged.')
 para(z['joint'])
 para('S43. Common pre-interruption decisions',True)
 para('S4 is first reproduced with its full-day scenario traces. The low-price battery plan uses a coefficient of 0.50 CU/kWh, a total of 115.198 kWh and equal member limits. It is distinct from the load-proportional policy. With the corrected profiles, intact-grid preparation under time-of-use prices gives no failures. A flat 0.75 CU/kWh gives 302 failures and a peak of 17.737 kWh.')
 para('For a separate common-history test, all paths use the intact load and renewable forecasts until onset. From onset to day-end the original path multipliers apply. Grid and tie restrictions apply only during the actual outage. A least-cost intact schedule is computed once per day under each policy. Generation, imports, curtailment, conversion, charging, discharging and storage states are fixed to that schedule before each onset. Equivalent tie circulations can be replaced by the intact flows because nodal injections and transfer availability coincide. Recourse after onset has full information. The full-information benchmark is computed on these same modified traces. No out-of-sample frequency is inferred.')
 para('Reserve floors are imposed at the ends of hours 15, 16 and 17 on the intact schedule, covering the three possible start times. A floor is a lower bound on actual battery energy. Charging losses, rates and the terminal constraint remain active. The cost column is the mean optimized intact-day cost for the low-price battery plan on 302 later days, excluding investment. Costs under different tariffs are not comparable welfare measures.')
 table('Table S43. Exceedance counts on 302 later days / 68 earlier days from 2015. P and G use the same graded test. L* denotes the historical low-price design with equal limits.',z['preptable'])
 if z.get('prepared'):table('Table S43a. Worst normalized ratio on the 302 later / 68 earlier days. Last column gives mean intact-day cost in CU for P / G on the later dates. All requested reserve floors were reachable.',z['prepared'])
 para('For L*, moving from a flat tariff without a floor to a 90% floor costs 2.065 CU per intact day on average. The number of later exceedances falls from 155 to 35. The 70% floor gives 156 failures. Least-cost schedules at different floors need not be nested in service quality, so these points do not identify a minimum sufficient reserve.')
 para('S44. Fixed-investment audit outside the investment set',True)
 para('We keep the 100 investment indices, then form their exact complement in the 1,000 ordered window–disturbance pairs. S18 supplies 90 previously studied pairs. The other 810 are reported separately. POOL and GRAD face identical profiles, tie availability, fuel limits, voltage constraints and a common graded test. Weather hours may overlap. The results are a finite enumeration, without a sampling-based confidence interval.')
 para('A positive heat deficit even at maximum available CHP input certifies physical infeasibility because the portfolios have no other heat source. Otherwise we minimize the worst normalized zonal loss, and separately minimize normalized total loss. A worst ratio below 10⁻⁹ brackets the aggregate optimum between zero and that ratio. Ratios above 1.000005 fail. Solver exceptions and excessive residuals are unresolved and are never counted as physical failures. A total-budget failure takes precedence over a local excess.')
 table('Table S44. Disjoint outcome counts. Masked denotes aggregate compliance with joint local failure.',z['heldtable'])
 para(z['pairtext'])
 if z.get('severity'):
  para(z['severity']);para(z['hindnote'])
  table('Table S44a. Minimum critical ENS summed over physically feasible dispatch problems (kWh), with 2015 shown separately. S18 and New partition All. The sums are unweighted diagnostics across scenarios, not annual ENS.',z['ens'])
  para('A stored zero for a bracketed optimum can understate the summed ENS by at most 0.0023 kWh per plan over 900 tests. Heat-infeasible cases have no ENS optimum and are counted separately.')
 para('S45. Duration verification and the restoration boundary',True)
 para(z['bridge'])
 para('S46. AC balance and technology sensitivities',True)
 para('The reference adjustment from the balanced AC sweep is assigned to the actual CHP at each island reference. We convert active adjustment to fuel input at efficiency 0.35, update thermal output at 0.45, and test fuel, heat, successive-hour ramps and reactive limits. A positive balance correction draws on upward capability. The connected grid is outside this island test. Voltage compliance and adequacy of reference generation are distinct checks.')
 para(z['acext'])
 para('The active correction of largest magnitude across the original twelve cases is −11.4094 kW at reference bus 76 in hour 41 of event 22 for EQ. It calls for a reduction in CHP output. A separate one-step redispatch uses the first sweep of profile 19. For each island reference and hour, we reserve the magnitude of its previously observed reactive correction plus 0.05 kvar on the side indicated by the correction. We solve the tightened linear model again and repeat the balanced sweep with the new schedule. This is a retrospective sensitivity, with a small numerical cushion and a fixed reference selection. It gives neither a necessary reserve requirement nor an AC optimum.')
 table('Table S46a. Profile 19 after one reactive adjustment. Original denotes 36 h from hour 24. The other durations start at hour 3. POOL and GRAD columns give the optimized local ratio. The last columns count voltage and reference-limit violations across both plans after the second sweep.',z['mapped'])
 para('The original GRAD ratio now exceeds one. Supplying the required reactive margin can therefore change service classification, even when the AC replay has no remaining reference-limit violation. The restricted dispatch set does not rule out a different feasible balancing policy.')
 if z.get('mix'):
  para('In a separate reoptimization at three-hour resolution, events 19 and 23 constrain the investment and the original middle-ranked normal window prices operation. The fuel stress multiplies the outage fuel fraction by 0.8. The gas-price stress multiplies the normal fuel price by 1.5. The battery stress halves its annual capacity coefficient with throughput cost unchanged. Each change is applied separately. These perturbations measure sensitivity, not market forecasts or hourly certification of the 100 events.')
  table('Table S46b. Two-event reoptimization. CHP, boiler and pump entries are kW of input. Battery and thermal storage are in kWh.',z['mix'])
 checkfiles(d,'IJEPES_v26_Supplement')
def ancillary(z,caps):
 out=V/'Ancillary';out.mkdir(exist_ok=True)
 def write(key,lines):
  d=docx.Document();d.styles['Normal'].font.name='Times New Roman';d.styles['Normal'].font.size=Pt(11.5)
  for s in lines:d.add_paragraph(s,style='List Bullet' if key=='Highlights' else 'Normal')
  d.save(out/('IJEPES_v26_'+key+'.docx'))
 hi=['A total loss limit can hide local shortfalls even after optimal redispatch.','One shared set of zonal limits needs 3.581 kWh across 359 planning days.','The same pooled assets need 2 kWh when limits can change each day.','The net-peak plan needs 1.078 kW of extra local CHP fuel input at site 2.','A common pre-outage schedule changes the value of stored energy.']
 assert max(map(len,hi))<=85
 write('Highlights',hi);write('Figure_Captions',caps+['Graphical abstract. The four daily service tests use the same pooled investment. The feeder curves refer to one profile and onset under linear dispatch. Plotted in Matplotlib 3.11.2 from archived records with coding assistance from OpenAI Codex (GPT-6).'])
 assert len(caps)==10 and all(t.startswith('Fig. '+str(n)+'.') for n,t in enumerate(caps,1)),[(n,t[:16]) for n,t in enumerate(caps,1)]
 write('Cover_Letter',['Dear Editor-in-Chief,',f'Please consider our original research article “{title}” for the International Journal of Electrical Power & Energy Systems.',
 'Utilities often specify local service commitments before they know which district an outage will isolate. Our study determines whether the same installed assets can meet these commitments through redispatch. It separates the effects of measuring risk locally, fixing allowances across dates and prescribing their shares.',
 'In a three-microgrid benchmark, a 2 kWh allowance sufficed on every planning day when the split could change. Committing to a single split raised the minimum to 3.581 kWh. We then evaluated how pre-interruption schedules and fuel availability affected the result. '+z['held'],
 'The work connects distribution planning, multi-energy conversion and contingency analysis. We include reproducible model inputs and paired dispatch records. The feeder represents a balanced system, and the study reports the balancing requirements of its AC checks separately.',
 '[Complete author approval, submission declarations, artwork disclosures and data access details before sending.]','Sincerely,','Guoqing Wang, corresponding author','University of Chinese Academy of Sciences'])
 write('Author_Checklist',['INTERNAL REVIEW • do not upload as a declaration','Competing interests  ______________________________','Funding source, award and sponsor role  ______________________________','Final authors, order, affiliations, CRediT and approvals  ______________________________','Prior dissemination and simultaneous submission  ______________________________','AI figure numbers, actual tools and caption wording  ______________________________','Repository, data licence and reviewer link  ______________________________','Confirm APC responsibility and any institutional agreement  ______________________________'])
 write('Declarations_Worksheet',['Author review only. Replace all blanks with confirmed facts before submission.', 'Funding and role of sponsors','____________________________________________', 'Data availability, persistent identifier and sharing restrictions','____________________________________________','CRediT contributions by author','Yuankai Zhang  __________________','Guoqing Wang  __________________','Jianming Zhu  __________________','Jun Huang  __________________','AI-assisted work and illustrations','ChatGPT and Codex (OpenAI) assisted with drafting, revision, implementation, testing and plotting code. The authors should specify other tools, image numbers, generation or modification steps, and their review of the resulting material.','____________________________________________'])
 write('Competing_Interest',['Declaration of competing interest','[Awaiting declarations from all authors. Complete the journal declarations process before submission.]'])

if __name__=='__main__':
 z=json.loads(Path('results26.json').read_text())
 main(z);main(z,True);supplement(z)
