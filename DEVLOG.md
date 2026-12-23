# DEVLOG

## 2026-12-23 10:16 +08
- 改了什么：新增插件根目录、目录名与插件 ID 一致、主流 Agent 兼容三项规范；检查脚本增加插件目录与通用清单校验，执行规范与偏好索引同步。
- 为何：用户要求将刚完成的插件迁移经验固化为后续通用插件原则。
- 涉及：`references/plugin-norms.md`、`references/preferences.md`、`references/agent-check.md`、`references/cross-reference.md`、`scripts/run_agent_check.py`、`README.md`、`README-EN.md`、`DEVLOG.md`。路由与技能类型不变。

## 2026-12-18 22:07 +08
- 改了什么：接收工作流程技能迁来的项目规则编写正文（`references/project-rules.md`，原 §1–11）与两个示例模板（`examples/agent-adapter.md`、`examples/project-rule-bootstrap.mdc`），并接收大仓库探索（`references/repo-exploration.md`）；原来指向工作流程技能的路径改为本技能内路径，总目录路由加一行「项目规则与仓库探索」。关联记录补上三份新文件与两个示例的条目，项目规范、规则规范、公共规范、内容边界和技能编写里的指针同步改为本地节（项目规则的写作模板和完成清单随正文一起进来）。工作流程技能的验收实践未迁来，留在那边的 `references/acceptance.md`。
- 为何：采纳 Opus 5.5 的工作流程技能优化方案——项目规则的编写规范与检查口径本来就同属规范检查，迁到同一技能后指针本地化，工作流程技能只留工作流程本身。用户要求按方案改完做测试。
- 涉及：`references/project-rules.md`、`references/repo-exploration.md`（新迁入）、`examples/agent-adapter.md`、`examples/project-rule-bootstrap.mdc`（新迁入）、`SKILL.md`、`references/cross-reference.md`、`references/content-boundaries.md`、`references/common.md`、`references/project-norms.md`、`references/rule-norms.md`、`references/skill-authoring.md`、`examples/agent-snippet.md`、`DEVLOG.md`；两份说明页未写项目规则细节，未改。

## 2026-12-16 22:15 +08
- 改了什么：新检查的放置口径补上适用范围判断，与工作流程技能的纠错规则同步：只针对一个项目的检查留在该项目里并记进其 AGENTS.md 的规则↔强制表，跨技能的进固定体检脚本，单技能领域的进该技能脚本目录；门禁流程、必备条、关联记录与两份介绍同步。
- 为何：用户提出建检查前要判断它是否只针对当前项目，是则只存项目里并记进 AGENTS.md；正文在工作流程技能的纠错规则，本技能各处口径随之同步。
- 涉及：`references/agent-check.md`、`references/hub-norms.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无标题改名；体检脚本本身未改（范围判断是判断类，项目内记录由已有的规则↔强制表检查强制）。

## 2026-12-15 14:50 +08
- 改了什么：把 `opencode-spec.md` 里的全局配置根路径从 `~/.config/opencode` 改成 `~/.blackbean`——全局技能目录、全局配置文件 `opencode.json`、全局指令文件 `AGENTS.md` 三条路径改写；带「observed」的说法按今天（2026-12-15）在本机的复看重写：技能目录与 `opencode.json` 确实在该根下，`AGENTS.md` 尚未存在；并补一句 2026-12-15 之前的根目录 `~/.config/opencode` 已废弃不用。
- 为何：本应用 2026-12-15 把全局配置根目录迁到 `~/.blackbean`，旧目录不再使用（依据：本机全局技能与配置文件的实际位置）。原 spec 写的是旧路径，代理据此把内容写进了已废弃目录。
- 涉及：`opencode-spec.md`、`DEVLOG.md`；两份 README 只述能力与触发，未写该路径，不改；`references/cross-reference.md` 不登记 `*-spec.md`，不改；`kind.txt` 仍为底本。

## 2026-12-12 02:00 +08
- 改了什么：在 `references/preferences.md` 的 Working style 里加了一条“一次纠正，整类处理”：用户指出一处问题时，同一原因的其他位置在同一轮一起改掉，用户本来要追问的判断（教训写到哪、还牵连哪些任务和文件、设计里的占位入口有没有负责的任务）自己先做，不等他逐条点名。
- 为何：用户 2026-12-12 说“你能不能别我说一句你做一点”，当天同一条对话里他连续逐条指出了同一类遗漏（任务台没有按定稿原型全面对齐、没挂回调、设置页被裁掉一行）。
- 涉及：`references/preferences.md`、`DEVLOG.md`。没有改标题和文件名，不需要同步交叉引用；没有新增可脚本化的检查。

## 2026-12-12 00:10 +08
- 改了什么：①体检脚本新增三项检查：更新日志的顺序（标题行必须在最前面、条目按时间从新到旧）；项目检查里新增「模型档位」检查，调用工作流技能里的档位检查脚本，看当前 agent 的各档位模型是否都指定好、当前项目有没有覆盖文件；演进型技能的更新机制检查保留。②技能写作规范里，演进型新增「主动发掘」一节：做完与演进型技能领域有关的事后，主动想一次这次的工作暴露了什么是技能还没有的（重复手动步骤、用户说过的偏好、带原因的失败、值得留的案例、被证明写错或过时的内容），按更新机制放进该技能；会改变技能用途或触发方式的先问用户。③把此前被我写在标题行上方的两条更新日志挪回标题下面。
- 为何：用户 2026-12-11 要求：项目里要检查各档位模型是否在当前 agent 里指定好、项目有没有覆盖文件；所有演进型技能由我主动发掘能变成技能一部分的内容；每个被指出的错都要想能不能变成脚本检查——更新日志顺序写错就是这样一个错。
- 涉及：`scripts/run_agent_check.py`、`references/skill-authoring.md`（§ Skill kind）、`references/agent-check.md`、`DEVLOG.md`；标题无改动，关联记录无需修改；中英文介绍列的检查需同步时已一并核对。

## 2026-12-11 23:10 +08
- 改了什么：检查脚本新增两项检查（两个深度都跑，对每个技能）：`skill-mention`——技能文字（md、py、ps1、yaml，不含 DEVLOG.md）里提到的 `jeffrey-…-skill` 名字，必须是技能根目录下真实存在的技能，否则给待判断项（每个文件同一个名字只报一次）；`evolving-loop`——`kind.txt` 为「演进」的技能必须写明更新循环（有 `references/update-loop.md` 或 `references/learn-from-runs.md`，或 SKILL.md、其他参考文件里出现「更新标准」或 update loop），否则给待判断项。同步检查的标志表新增 `EDITING_PROTECTED`（主干或基线分支上有未提交修改，必须修）。`agent-check.md` 流程第 3 步写明这两项；两份 README 的检查项列表补上同步、技能提及、更新循环。
- 为何：用户要求每个被指出的错误都要先判断能否做成脚本检查，能做就做；今天有两个错误是手工发现、门禁脚本没拦住：一是删除某个技能后文字里还残留对它的提及，二是演进型技能没有更新循环。这两个现在都成了检查。
- 涉及：`scripts/run_agent_check.py`、`references/agent-check.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；标题无改动，关联记录无需修改。

## 2026-12-11 22:40 +08
- 改了什么：写完技能后给用户的简报改了格式：原来要求列出改了哪些文件、写出读取的具体路径，现在改成三块：改了什么（按内容说，不列文件）、带来的变化（好处、风险、需要用户接受什么）、怎么触发（只在触发方式变了时写，用用户自己的话）；演进型的「更新条目」也改成按内容说。偏好里补一句指向对话规则里的汇报格式。
- 为何：用户 2026-12-11 要求每次汇报先讲改了什么，再讲带来的具体变化，不讲代码文件和专业术语；原简报格式与此冲突。
- 涉及：`references/skill-authoring.md`（§ Post-write user brief、§ Skill kind）、`references/preferences.md`（§ Working style）、`DEVLOG.md`；标题无改动，关联记录无需修改；中英文介绍未描述简报格式，无需修改。

## 2026-12-11 22:00 +08
- 改了什么：检查脚本新增 `sync` 检查（两个深度都跑，对每个 git 检出的技能）：调用工作流程技能的 `git_state.py`，查技能是否停在该在的分支、是否落后远程分支、是否落后远程主干，并按标志映射成必须修或待判断；新增 `--agent NAME`（缺省取环境变量 `AGENT_APP`，都没有则跳过并给一条待判断提示）和 `--no-fetch`。`agent-check.md` 的深度表快查一行和流程第 3 步同步写明，跨引用记录补上对 `git_state.py` 的引用。
- 为何：用户要求能用脚本检查的就做成脚本、不写成文字；并要求使用前的检查包含是否落后远程主干。
- 涉及：`scripts/run_agent_check.py`、`references/agent-check.md`、`references/cross-reference.md`、`DEVLOG.md`；两份 README 只写「使用前快查」，没有列快查的具体项，无需修改。

## 2026-12-11 20:45 +08
- 改了什么：去掉与虚幻引擎技能的全部关联：技能写法里「域别名」去掉「（虚幻引擎）」，自动挂载的现状清单里去掉该技能一项；检查脚本里不再把虚幻引擎远程控制端口 30010 当作可豁免的默认端口（默认端口集合改为空），注释同步。
- 为何：用户要求全局技能不再保留任何与虚幻引擎技能的关联；已检索，现有内容里没有出现该端口，脚本结果不变。
- 涉及：`references/skill-authoring.md`、`scripts/run_agent_check.py`、`DEVLOG.md`；无 `##` 标题改动，关联记录与中英文介绍无需修改。

## 2026-12-11 10:50 +08
- 改了什么：项目规范加一条：中立的项目 `AGENTS.md` 不写任何 agent 的基线分支名；检查表加一行「基线分支」查这一点。规则规范里「某个 agent 在技能仓库里的专属说明放哪」一行补一句：这条基线分支只在该 agent 有专属文件时才有，第一次需要时再建。
- 为何：用户指出项目 `AGENTS.md` 不用写基线分支是什么，并定了默认流程是先合进主干、有专属说明文件才再进 `<agent>/main`（见工作流程技能 Git 工作流程一节）。分支名是 agent 专属信息，写在中立文件里既违反中立，对没有说明文件的项目还是错的。`hub-norms.md` 里相关几条本来就写「没有就创建」，不需要改。
- 涉及：`references/project-norms.md`、`references/rule-norms.md`、`DEVLOG.md`；无 `##` 标题改动，`kind.txt` 不变。

## 2026-12-11 10:20 +08
- 改了什么：合入主干 2026-12-10 的一条改动（把工具术语通用化、补上专属说明文件的索引行）。入口、示例、内容边界、记忆规范四处自动合入；`references/skill-authoring.md` 里主干改措辞的三节（局部读取、正反面规范、该松该紧）在本分支已搬到 `references/common.md`，所以冲突按本分支结构解决：这几节在 `skill-authoring.md` 里保持已删，主干对它们的两处措辞改动（「default-Read」改成「按默认整篇读」的说法）落到 `references/common.md` 里它们的新位置。
- 为何：用户要求把所有没进主干的技能按流程合并进主干；本分支比主干落后一条提交且有一处冲突，先把主干合进来再走合并请求。
- 涉及：`SKILL.md`、`examples/agent-snippet.md`、`references/common.md`、`references/content-boundaries.md`、`references/memory-norms.md`、`references/skill-authoring.md`、`DEVLOG.md`；无 `##` 标题改动，`kind.txt` 不变。

## 2026-12-10 11:45 +08
- 改了什么：新增当前 Agent 专属说明文件 `antigravity-spec.md`（写明全局技能与配置发现路径、插件与 MCP 目录、工作区规则与技能路径、`SKILL.md` frontmatter 与按需加载方式、Windows 下 `run_agent_check.py` 调用方式、内置子代理类型及通用术语映射表）；在 `SKILL.md` 末尾补齐 `<agent>-spec.md` 索引行；并将共用文件中的 `AskQuestion`、`Read / Grep`、`Glob / Grep / Read`、`Default-Read` 改为通用描述。
- 为何：用户要求按当前 Agent 规范完成适配，并将共用文件中的专属术语改为通用描述、专属术语写入 `antigravity-spec.md`。
- 涉及：`antigravity-spec.md`（新）、`SKILL.md`、`references/content-boundaries.md`、`references/memory-norms.md`、`references/skill-authoring.md`、`examples/agent-snippet.md`、`DEVLOG.md`；人类自述页与关联记录未涉及能力或引用变化，未改。

## 2026-12-07 20:12 +08
- 改了什么：把主干今天新增的去文字审查接进本分支的四模块结构——新增 `references/de-prose-audit.md`；入口路由表在「怎么检查」模块加一行；`references/agent-check.md` 的深度表与跨域检查表加「可强制的文字」和「规则↔强制表」两行；`references/hub-norms.md` 文件索引按模块登记新文件；检查脚本新增「规则↔强制表」检查（来自主干）；主干今天的日志原样并入。
- 为何：用户要求拉取全局技能更新。本分支停在 12-03 的四模块重组版，主干今天新增的去文字审查与规则强制表检查没有进来；合并时保留本分支结构，把主干内容接进来，主干本身未改。
- 涉及：`SKILL.md`、`references/agent-check.md`、`references/hub-norms.md`、`references/cross-reference.md`、`references/de-prose-audit.md`（新）、`scripts/run_agent_check.py`、`README.md`、`README-EN.md`、`DEVLOG.md`；`kind.txt` 未改（仍为底本）。

## 2026-12-07 13:40 +08
- 改了什么：新增 `references/de-prose-audit.md`——给代理看的文字逐条主张分三类（复述代码的删、可机械强制的变成类型／检查／测试并把原文删干净、不可约的判断留下且写短），留下的文字要在真实任务上挣到位置（预先登记去留标准、几种条件各跑几次、只评盲化的差异和产物、评审用另一家厂商的模型），运营／运行时／安全类规则在真正有强制代码并验证通过前不许删；路由表、检查门（深度与跨域表）、枢纽规范文件索引、关联记录、两份 README 同步。检查脚本新增「规则↔强制表」检查：项目 `AGENTS.md` 全查时认表头（规则＋强制，中英文都认），没有表算待判断，强制栏空算必须修，写了「没有机制」的算待判断；快查不跑这一项。
- 为何：用户 2026-12-07 裁定两件：去文字审查的归属定在检查技能（内容审查的标准与做法回到检查门这一家，工作流程技能只留触发和指针）；规则↔强制表进体检脚本，让「每条规则写明什么东西强制它」变成机器检查，而不是又一段文字。
- 涉及：`references/de-prose-audit.md`（新）、`SKILL.md`、`references/agent-check.md`、`references/hub-norms.md`、`references/cross-reference.md`、`scripts/run_agent_check.py`、`README.md`、`README-EN.md`、`DEVLOG.md`；`kind.txt` 未改（仍为底本，本次由用户直接下令）。

## 2026-12-03 23:50 +08
- 改了什么：记忆写入规范改为「写入前必须先问用户」：新增、修改、删除任何记忆条目（含索引行、用户画像更新，含用户亲口要求记住或忘记的）都先用问题卡片展示范围、改动和理由，用户同意后才写；检查表加「写入许可」一行；读取一节里「发现过期就直接更新」改为提出修改建议走同一道门；两份 README 的功能介绍各加一条。
- 为何：用户 2026-12-03 明确「以后写入记忆前必须问我，我发现你还是没法判断什么该写入记忆」，适用所有写入。
- 涉及：`references/memory-norms.md`、两份 README、`DEVLOG.md`；关联记录无文件或小节增删，未改；工作流技能里「记忆更新」一节的对应写法待另行同步。

## 2026-12-03 20:13 +08
- 改了什么：按「内容大模块」逻辑重组全文。入口路由改为四个模块（通用／全局／项目内／怎么检查）；新建 `references/common.md`，承载两边共用的规范与九条结构原则（一个内容一个家、通用层是底线不是全文、判定条件写在上一层、特化只追加不推翻、结构按分类入口按处境、通用层短到能读完、深度不超过三层、先删再分、描述总结与触发同句）。文件语言、措辞禁令（应用名／人名）、肯定否定配对、松紧判据、局部读取、人类页一对与更新日志格式从 skill-authoring 迁入 common，成为唯一家；skill-authoring 只留技能特有内容，描述规范改为「总结与触发同句、触发词在前 300 字符」。content-boundaries 新增 § Skill placement（技能放全局还是项目内）；rule-norms 新增 § User-level AGENTS.md；project-norms 改为回答三个项目问题（何时写项目 AGENTS.md、何时用当前应用的特定规则格式、项目内技能怎么写）；agent-check 的域路由、深度、跨域检查接入 common，并新增「一个家」与「引用的 § 标题存在」两项；hub-norms 文件索引按模块重排，删掉与 common 重复的人类页／语言／措辞正文。
- 为何：用户要求按「先通用后特殊、按内容大模块拆标题、同一内容不重复写」的原则重写检查技能，并把这套原则写进技能本身。卡片裁定：描述总结在前、边界／写法／语言都放通用、检查门禁独立顶层、插件与记忆归全局各一节。
- 涉及：`SKILL.md`、`references/common.md`（新）、`skill-authoring.md`、`content-boundaries.md`、`rule-norms.md`、`project-norms.md`、`agent-check.md`、`hub-norms.md`、`plugin-norms.md`、`memory-norms.md`、`preferences.md`、`cross-reference.md`、`examples/agent-snippet.md`、`README.md`、`README-EN.md`、`DEVLOG.md`。外部指针同步：工作流程技能 `SKILL.md` § Updating skills、`AGENTS.md`、`references/project-rules.md` 三处、`references/external-cli-dispatch.md`、`references/cross-reference.md`；配置技能 `references/hub-norms.md` 两处；技能队根 `AGENTS.md`。`kind.txt` 未改（用户未要求换类型）；`sync-on-update.md` 引用的节仍在原位，未改。

## 2026-12-03 17:05 +08
- 改了什么：记忆单一 home 口径收紧：memory-norms § Write 与 content-boundaries § Precedence 的「规则进技能后记忆最多留指针」改为「整条删除记忆条目（先吸收独特事实）、不留指针」。
- 为何：用户 2026-12-03 卡片裁定以其 2026-11-25 更严裁决「整条删、连指针都不留」为准。
- 涉及：`references/memory-norms.md`、`references/content-boundaries.md`、`DEVLOG.md`；README 未涉及此细节，未改。

## 2026-12-03 16:25 +08
- 改了什么：content-boundaries § Rule creation workflow 的 B/C/D/E/F 去重：inline/satellite 门、.mdc 模板、frontmatter 字段表、约束、两个 YAML 范例原本整段复述工作流程技能 project-rules 的内容，现改为指向 project-rules §1.1.1 / §3 / § Frontmatter / § Constraints（唯一家），删掉本地模板与字段表。
- 为何：用户 2026-12-03 下令跨家去重；本文件自称「Domain norms stay in their own files」，.mdc 格式属 project-rules。
- 涉及：`references/content-boundaries.md`、`DEVLOG.md`；README 仍按高层能力描述，未改；关联记录无文件增删，未改。

## 2026-12-01 22:40 +08
- 改了什么：边界决策树里「管配置目录自身的指令进用户级 `AGENTS.md`」改成按「是否每次会话都必须遵守」分派：每次都要遵守的才进用户级 `AGENTS.md`（总共不超过 10 行），只在某一类情境才用的（含动配置目录、同步、装插件）进拥有它的技能，靠 `description` 触发；冲突优先级里对应一句同步改；规则检查表加一行「用户级范围」。
- 为何：用户级 `AGENTS.md` 每次会话全文注入，配置目录的事只有动它时才用，放在里面做不到按需触发，也让同一内容容易在技能和全局规则里各写一份。
- 涉及：`references/content-boundaries.md`、`references/rule-norms.md`、`DEVLOG.md`。

## 2026-12-01 19:55 +08
- 改了什么：①「不写人名」那条规范改成：指使用者每次都写「用户 / the user」，不用任何代词代指，既不写「他、he、his、him」，也不用「they、their」代指用户；记忆规范里对应的两处同步。②检查脚本新增提醒项：正文里出现 he / his / him / she / her、「他」「她」时列为待判断，由人判断是不是指用户（代码片段、规范里的举例行、「其他」这类词不算）。
- 为何：用户 2026-12-01 明确「代指我的只能是用户」；之前规范写的是用中性代词，仍会让 they/their 留在正文里。
- 涉及：`references/skill-authoring.md`、`references/memory-norms.md`、`references/agent-check.md`、`scripts/run_agent_check.py`、两份 README、`DEVLOG.md`。

## 2026-12-01 16:50 +08
- 改了什么：①写技能的规范里，「问到技能自己的内容也要加载」那条改成「让描述承载技能涉及的内容」：把它的主题、规则、功能按用户会用的说法列出来，被问到相关内容时靠内容列表自己就能匹配；不再写「问到本技能时也加载」这类通用句，并注明实测依据。②偏好页对应一条同步。③本技能自己的描述删掉那句通用话；前面列出的覆盖内容本来就够。
- 为何：用户 2026-12-01 说想的是把技能涉及的内容作为描述，并让实测已有描述不加那句话能不能加载。实测：设计品味、说人话两个技能，在问题里不提技能名字、只问它们内容范围内的事时，都靠已有的内容描述加载并答对，没有那句通用话。
- 涉及：`references/skill-authoring.md`、`references/preferences.md`、`SKILL.md`、`DEVLOG.md`；检查脚本不变（提醒的是前 300 字符有没有写加载时机）。

## 2026-12-01 14:50 +08
- 改了什么：①「叫法」从每个技能必填改成可选：只有用户已经有一个常说的名字时才记，记在描述里、放在情形之后；不再要求先问用户要叫法。②「描述：什么时候加载」一节改为按情形匹配：每一种需要它的情况都写成动作加对象，用用户描述需求时的话来写；新增两条：用户问「这个技能里有没有某条规定或功能」也是加载情形，必须写进描述；技能头部带 `disable-model-invocation: true` 就永远不会按描述加载，只有用户明确选了仅手动才允许。③检查脚本：去掉「没有中文叫法」和「叫法晚于第 300 字符」两条提醒（它们的前提不成立），新增「技能被设为仅手动」的提醒。④本技能自己的描述去掉触发词清单，改成「用户问这些规范说了什么或有没有覆盖某事时也加载」。⑤偏好页和另外两处对叫法的提法同步。
- 为何：用户 2026-12-01 指出不是每个技能都需要中文叫法，更值得做的是按用户的描述自动匹配；并举例，问工作流程里有没有某条规定时就该调用工作流程技能。核对三个描述不合格的技能时还发现仓库同步技能带着仅手动标记，等于永远不会被自动调用，这比叫法缺失严重。
- 另：本技能的描述开头补上用户常说的两种说法「创建一个XX的skill」「加一条XX规范」，路由表里「加一条规范」并入「内容该写到哪」那一行。用户 2026-12-01 举例，这两种说法就该调用本技能；原描述只写了创建或修改技能、规则，没覆盖「加一条规范」。
- 涉及：`references/skill-authoring.md`、`references/preferences.md`、`references/agent-check.md`、`references/sync-on-update.md`、`scripts/run_agent_check.py`、`SKILL.md`、`DEVLOG.md`；关联记录里的章节名不变（`§ Spoken names` 仅标题加了 optional），无需改动；两份 README 没有列叫法要求，无需改。

## 2026-12-01 14:10 +08
- 改了什么：①写技能的规范新增一节「描述：什么时候加载」：描述要写清每一种需要它的情况（动作加对象，加上用户真正说的词），触发条件和中文叫法必须在前 300 个字符以内，开头写「什么时候加载」而不是「它是什么」，描述里写的情况正文里都要有对应规范。②检查脚本新增描述检查（提醒级）：前 300 字符没写加载时机、中文叫法晚于第 300 个字符、没有中文叫法，都会提醒。③本技能自己的描述按这条重排：触发条件和十来个触发词放最前面，原来 953 字符以后才出现的中文触发词不再被截断；偏好页加一条，关联记录同步。
- 为何：用户 2026-12-01 要求每个技能的描述都写清楚触发条件，不能写了却经常不被调用。实测应用给 Agent 的技能列表把描述在约 300 字符处截断，本技能的中文触发词原先在第 953 字符，等于一直看不到；而且上一次补全覆盖范围时我又往后面加了内容，把情况推得更糟。
- 涉及：`references/skill-authoring.md`、`references/preferences.md`、`references/cross-reference.md`、`scripts/run_agent_check.py`、`SKILL.md`、`DEVLOG.md`。其他技能的描述尚未按此核对，见汇报。

## 2026-12-01 13:40 +08
- 改了什么：①触发描述补全需要加载本技能的情况：除原有的技能、插件、MCP、记忆、项目规则、应用规格外，加了安装、改名、移动，项目的自述文件和更新日志，用户级规则、全局命令、钩子，子代理定义，设置文件（启用哪些插件、命令行设置），并补了对应的触发词。②规范正文跟上：规则规范的管辖范围加钩子和子代理定义，检查表加一行「子代理定义」；插件规范检查表加一行「设置文件」（只放启用的插件列表和命令行设置，不放密钥、绝对路径、本机值）；总检查文件的覆盖内容表同步。③提交、合并、推送配置仓库经用户确认不算，仍归工作流程技能。
- 为何：用户 2026-12-01 要求把所有需要本技能的情况写进触发描述，拿不准的先核对；核对后用户裁定子代理定义和设置文件算进来、推送配置仓库不算。描述写了而正文没有规范会变成空头触发，所以正文一起补。
- 涉及：`SKILL.md`、`references/rule-norms.md`、`references/plugin-norms.md`、`references/agent-check.md`、`README.md`、`README-EN.md`（覆盖范围和触发说明同步）、`DEVLOG.md`。

## 2026-12-01 13:05 +08
- 改了什么：`SKILL.md` 的触发描述加一句：创建或修改的每个技能，写的时候就按本规范，不是写完再对；汇报前跑完整检查，并自己判断需要人来判断的几项（禁止项是否配对、放开还是写死、原则先于例子）。
- 为何：用户 2026-12-01 指出「创建或修改技能都要符合本技能的原则」应该写进触发描述，因为描述是每一轮都会暴露给 Agent 的部分，只写在规范正文里读不到。
- 涉及：`SKILL.md`、`DEVLOG.md`；规范正文和偏好页上一条已同步，无 `##` 标题改动，两份 README 描述的触发方式没变，无需改。

## 2026-12-01 12:40 +08
- 改了什么：①写技能的规范里「放开与写死」一节加两处：例子跟在原则后面，原则同一种失败重复出现后才补真实案例，不凭空编，案例索引为空也算满足这一层；审阅项要在写每一节时就对照，不等检查才发现。②写完汇报的一节加一步：汇报前先跑完整检查，自己判断需要人来判断的几项（禁止项是否配对、放开还是写死、有没有编造案例），能改的先改，只把该用户定的列出来。③偏好页「技能的形态与语言」加两条：原则先行例子后补；创建或修改技能写的时候就按本技能规范，汇报前跑完整检查。④关联记录同步。
- 为何：用户 2026-12-01 指出新建说人话技能时，示例里预置了现成答案、一条禁止项没有配对的肯定句，这些本该写的时候就发现，而不是检查时；并明确要求创建或修改技能都要符合本技能的原则，偏好是先写原则、原则多次失败再补具体例子。
- 涉及：`references/skill-authoring.md`、`references/preferences.md`、`references/cross-reference.md`、`DEVLOG.md`；两份 README 描述的触发和用法没变，无需改。

## 2026-11-29 18:55 +08
- 改了什么：`references/memory-norms.md` 的检查表加一行「人名」，必须做和禁止做各加一条：记忆条目、标题、文件名里不写人名，指使用者写「用户」并用中性说法；技能 id、仓库名、网址等固定标识符不在此限。
- 为何：用户 2026-11-29 要求偏好和记忆里也不能带人名，与技能里的规则一致。
- 涉及：`references/memory-norms.md`、`DEVLOG.md`；无 `##` 标题改动。

## 2026-11-29 18:40 +08
- 改了什么：`references/skill-authoring.md` 新增 § Person names (forbidden)：技能里任何位置（含标题和显示名）都不写人名；指使用者一律写「用户」，用中性说法（中文「用户」「用户的」不写「他」，英文 they 或 the user），其他人写角色或占位符；技能 id、文件夹名、仓库名、网址等固定标识符不在此限，但不抄进正文和标题；人名没有名单，靠读来判断。`agent-check.md` § Domains 的技能一行、`cross-reference.md` 引用表、两份 README 同步。
- 为何：用户 2026-11-29 要求把「不写人名、指用户一律写用户」这条要求写进检查技能，今后写技能时照此执行。
- 涉及：`references/skill-authoring.md`、`references/agent-check.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；新增一个 `##` 标题，关联记录已加引用；`kind.txt` 不变。

## 2026-11-29 18:20 +08
- 改了什么：`references/skill-authoring.md` § Auto-invocation 的现用清单里，去掉检查 skill 一项「由常驻改为内容触发、实测不挂载」的缘由，保留「内容触发」的结论和触发条件。
- 为何：用户 2026-11-29 裁定：「某天从哪里迁来、以前是什么」这类历史句可以删，历史归更新日志。
- 涉及：`references/skill-authoring.md`、`DEVLOG.md`；被引标题未改。

## 2026-11-29 17:40 +08
- 改了什么：正文、两份 README 和更新日志里仍指用户的「他、他的、him、his」改成中性写法（英文用 they/their，容易歧义处直接写 the user；中文写「用户」「用户的」），共十处。
- 为何：用户 2026-11-29 要求改成中性写法。
- 涉及：`DEVLOG.md`、`references/memory-norms.md`、`references/agent-check.md`、`references/content-boundaries.md`、`references/skill-authoring.md`；无 `##` 标题改动。

## 2026-11-29 17:10 +08
- 改了什么：全文去掉人名：把正文、两份 README 和更新日志里指代使用者的人名改成「用户」（英文写 the user），日期署名只留日期；脚本里的一处说明同步。技能文件夹名、仓库名、网址等标识符不动。引用工作流程技能里那一节的两处，随该节标题改名为「Asking the user」。
- 为何：用户 2026-11-29 要求所有技能和配置里不写用户本人或其他人的名字。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`、`scripts/run_agent_check.py`、`references/` 下七个文件；无 `##` 标题改动；`kind.txt` 不变。

## 2026-11-29 17:00 +08
- 改了什么：`references/skill-authoring.md` § Loose where judgment is needed, tight where it is not 里，「逐处问一句」改成「自己判断这一处要不要根据实际情况判断，拿不准再问用户」；这一节里不再出现人名（标题的日期署名去掉，「<人名>的决定」改成「用户的决定」）。两份 README 的对应句子同步。
- 为何：用户 2026-11-29 指出：判断「要不要按实际情况判断」是写技能的人自己的事，不该每处都问用户，只在拿不准时才问；并要求技能正文里不写用户的名字。
- 涉及：`references/skill-authoring.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；节标题的括号署名去掉，被引的标题主体未改，关联记录不改。

## 2026-11-29 16:05 +08
- 改了什么：`references/skill-authoring.md` 把「默认不限制模型自主性、只有两种例外可写死」重写为 § Loose where judgment is needed, tight where it is not：写 skill 时逐处问「这一处要不要根据实际情况判断」。要判断的地方只写结果、边界、怎么算做对，不规定做法，也不内置现成答案（模板库、案例库、对照表、「情况类似就照搬」）；不需要判断、结果是定的地方，写得很具体、一步一步写清楚；边界两种地方都写。检查项改为：要判断的地方规定了做法或内置了现成答案、该写具体的地方写得含糊，都标出来交用户决定。`agent-check.md`、`cross-reference.md`、两份 README 同步；并删掉上一条写进关联记录维护规则里的「特意写死」理由句。
- 为何：用户 2026-11-29 澄清了自主性的真正含义：只有需要根据实际情况判断的地方才要留给模型；不需要判断的流程反而要写得具体，流程本身有必要。上一版把所有流程都当成要放宽的对象，范围写宽了。上一条「读参考文件读任务需要的」仍然成立，读哪些文件看任务而定，属于要判断。
- 涉及：`references/skill-authoring.md`、`references/agent-check.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；节标题改名，关联记录里被引的标题已同步；`kind.txt` 不变。

## 2026-11-29 16:00 +08
- 改了什么：`references/skill-authoring.md` § Experience records 新增「记录还是改 skill 内容」一段：经验先留在记录里，只有能写成「做一件事的有序步骤」时才升级进 skill 本身的内容，写进对应参考文件的合适位置，并在记录上标明已转成步骤、去了哪里；出现次数多、语气重都不作为升级依据；写不成步骤的（偏好、数字、一次性失败、没有先后的内容）留在记录里，做事前先读；skill 自己写错或过时的文字不算经验，直接就地改。结尾 Must 一行同步。两份 README 的经验记录一条各加一句。
- 为何：用户 2026-11-29 指出要分清什么时候写进 memory、什么时候增加或修改 skill 内容，并裁定升级的唯一条件是能写成一个做事的有序流程；同时要求写进共用规范，产品开发 skill 的写法跟它一致。
- 涉及：`references/skill-authoring.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；被引的 `##` 标题未改名，关联记录不改；`kind.txt` 不变。

## 2026-11-29 15:40 +08
- 改了什么：`references/skill-authoring.md` § Partial read 去掉「只读一个参考文件、先搜标题再按行读」的做法规定，改成只写要的结果（上下文里只放任务需要的内容）；§ Thin hub 表里「只读一个匹配的参考文件」改成「读任务需要的」；`SKILL.md` 路由说明和 `references/agent-check.md` 流程第 2 步同步改成同样的说法。
- 为何：按新原则（默认不限制模型自主性）检查个人技能时，用户 2026-11-29 裁定这类读法规定放宽成只写结果；这里是源头，其他技能的同类说法照它改。
- 涉及：`references/skill-authoring.md`、`references/agent-check.md`、`SKILL.md`、`DEVLOG.md`；无 `##` 标题改名，关联记录不改。

## 2026-11-29 15:35 +08
- 改了什么：`references/cross-reference.md` 的维护规则里，「改文件前先读关联记录」一条补了一句理由，写明它是特意写死的固定步骤。
- 为何：按新原则（默认不限制模型自主性）逐个检查个人技能时，用户 2026-11-29 裁定这条保留，属于「步骤特别确定」，要在旁边写明属于哪种例外。
- 涉及：`references/cross-reference.md`、`DEVLOG.md`；无 `##` 标题改动。

## 2026-11-29 15:20 +08
- 改了什么：`references/skill-authoring.md` 在「正向、反向写法」一节之后新增 § Leave the model's autonomy alone：写 skill 默认不限制模型自主性，只写要什么结果、有什么边界、怎么算做对；只有两种情况可以写死步骤（步骤特别确定且基本不改；步骤很多或流程很长、不按固定顺序就容易漏或跑偏）；写死的步骤要能说出属于哪一种，为了结果稳定、省检查、以防万一都不算；边界照常可写。节末加一项需人判断的检查项：限制模型做法却说不出属于哪种例外的步骤，标出来交用户决定。`agent-check.md` § Domains 的 skill 一行补指向，关联记录和两份 README 同步。
- 为何：用户 2026-11-29 裁定：大模型的价值在自主性，不能为了要稳定结果就把它限制死；这条适用于所有 skill，要写进写作规范，并把所有个人 skill 按它过一遍。「特别长」经用户确认包含「步骤多、顺序乱了会漏」和「流程长、做到一半会偏」两种。
- 涉及：`references/skill-authoring.md`、`references/agent-check.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 `##` 标题改名；`kind.txt` 不变；其他个人 skill 的逐个检查另行进行。

## 2026-11-29 14:00 +08
- 改了什么：`references/skill-authoring.md` 新增 § Experience records：会积累经验的演进型 skill 统一存放结构——经验按「改进的是哪个 skill 的工作」归到那个 skill，放在它自己的 `memory/`，一种经验一个文件（倾向、踩坑，或按主题命名如预估对账）；文件开头是 `Distilled` 提炼表，下面是追加的 `Log` 记录；每条记录用 `###` 标题加加粗字段，`Applies to` 在前、`Logged` 在最后；内容只写通用事实，不写项目名、路径、账号；用之前先查提炼表，做完把新发现追加进去，出现规律就提炼。§ File roles 表加 `memory/` 一行；关联记录、两份 README 同步。
- 为何：用户 2026-11-29 讨论「纯执行要不要派新对话」的预估怎么积累经验时裁定：经验跨项目通用，应先判断它属于哪个 skill 再放进去，各 skill 的存放结构要一致，并要求把这条存放规范写进检查 skill。
- 涉及：`references/skill-authoring.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`kind.txt` 不变；产品开发 skill 的倾向和踩坑文件格式与新规范尚未完全对齐，待另行处理。

## 2026-11-29 11:20 +08
- 改了什么：偏好记录里「不加说明性小字」一条去掉指向 `jeffrey-web-dev-skill` hub-norms 的尾巴，偏好本身保留。
- 为何：该技能已改名为 `jeffrey-product-dev-skill`，且其中「安静界面」硬规则被用户删除（2026-11-29），原指向已失效；偏好是否保留仍待用户裁定。
- 涉及：`references/preferences.md`、`DEVLOG.md`。

## 2026-11-28 15:18 +08
- 改了什么：`references/preferences.md` § Working style 提问卡片那条把「合并成一轮」改成「一张卡只问一件事」，指针仍指向工作流程 skill 的提问规则。
- 为何：用户 2026-11-28 把提问卡片改成一张卡只问一件事，偏好页若仍写合并一轮会和现行规则打架。
- 涉及：`references/preferences.md`（§ Working style）、`DEVLOG.md`（本条）；无被引 `##` 改名，不改关联记录；两份说明页未写这一条细节，不改；kind.txt 不变。

## 2026-11-24 14:06 +08
- 改了什么：scripts/run_agent_check.py 新增 heading-language 必修项——agent 面向文件的标题必须纯英文（跳过 frontmatter 与代码块，正文比例检查原先漏掉少量双语标题）；本技能 SKILL.md 四个双语标题与 references/skill-authoring.md 四个含中文标题改为纯英文。
- 为何：用户指出双语标题违反语言规范且不想再重复；要求全舰队查一遍，并把这项可重复检查沉淀进脚本。
- 涉及：scripts/run_agent_check.py、SKILL.md、references/skill-authoring.md、DEVLOG.md；references/cross-reference.md 已核对，所引 § Spoken names 等改名后仍解析，无需改。

## 2026-11-24 13:45 +08
- 改了什么：命名禁令加「外部命令行派单目标」豁免。`references/skill-authoring.md` § Agent-app names 末尾新增豁免段：被禁名称作为 agent 代跑的外部命令行派单目标（命令、启动器/配置路径、模型键）时是工具标识符，可出现在记录该派单流程的共享文件（家：jeffrey-agent-workflow-skill `references/external-cli-dispatch.md`）；流程仍须任何代理照做即可，宿主应用命名与宿主专属流程进共享文件依旧禁止。`references/content-boundaries.md` § Judging agent-specific content 试金石后新增「派单目标命名不是宿主命名」段：归属测试 1／5 指宿主应用，不指被派单的工具。`scripts/run_agent_check.py`：NAME_EXCEPTION 加 `external-cli-dispatch`，新增 NAME_EXEMPT_FILES 跳过派单流程文件本身的名称检查。
- 为何：用户 2026-11-24 指示把 Cursor／Claude Code／Codex 派单流程迁进工作流程 skill 共享部分，选定共享参考文件落点；原禁令使这些名称无法进共享文件，先加豁免再迁移。
- 涉及：`references/skill-authoring.md`、`references/content-boundaries.md`、`scripts/run_agent_check.py`、`references/cross-reference.md`（skill-authoring 行组加派单文件引用与 Cites，content-boundaries Cites 加 § Agent-app names）、`DEVLOG.md`（本条）；README 对未描述禁令细节，无需改；无文件/标题增删改名。

## 2026-11-22 01:25 +08
- 改了什么：`references/content-boundaries.md` 删 § Loading model（四种家加载方式表＋推论段）——加载机制只是讲给用户听的背景，不是规范条文；读法行同步删该节指针。「规则不只放记忆」的规范结论已由决策树事实/指令分流与 memory-norms 单一归属条承载，不丢。`references/hub-norms.md` 文件索引行、两份 README 功能条去掉「怎么加载」表述。
- 为何：用户 2026-11-22：「什么时候加载只是我想知道这个不用是规范」。
- 涉及：`references/content-boundaries.md`、`references/hub-norms.md`、两份 README、`DEVLOG.md`；无被引节丢失（cross-reference 各组未引用 § Loading model），关联记录不变。

## 2026-11-22 01:10 +08
- 改了什么：`references/content-boundaries.md` 吸收工作流程 skill `references/rule-vs-skill.md` 整文件（该仓已删）：新增 § Rule vs Skill triage（决策标准表、启发式、两条核心判断、写作规范指针、分类确认流程）、§ Rule creation workflow（A–F，原文重复的 E 编号顺手改为 E/F）、§ Where agent-specific content lives、§ Judging agent-specific content（五条归属测试＋共用判定＋试金石＋行动）；决策树与试金石段的跨文件指针改为内部节指针；外部指针补全限定（project-rules §1.1.1、skill-authoring 各节、rule-norms § Which home、工作流 SKILL.md § Agent-specific spec index）。`SKILL.md` 路由行意图扩（Rule vs Skill／创建规则／归属判断）、触发词补 创建规则／rule vs skill／规则还是技能／归属判断；`references/rule-norms.md` 头部与 § Which home 正典指针改本文件；`references/project-norms.md` 治理文件表存放指针改本文件；`references/preferences.md` 分类偏好指针改本文件；`references/cross-reference.md` 本文件组扩为完整被引/引用记录，skill-authoring 与 rule-norms 组的旧 sibling 引用行改名。
- 为何：用户 2026-11-22：「有边界文件就不需要 rule vs skill 了吧，都写到一起就好了」。
- 涉及：`references/content-boundaries.md`、`SKILL.md`、`references/rule-norms.md`、`references/project-norms.md`、`references/preferences.md`、`references/cross-reference.md`、`DEVLOG.md`；两份 README 功能条已述边界分派含分类与归属，无需再改。

## 2026-11-22 01:03 +08
- 改了什么：跨 skill 复述清成指针。`references/content-boundaries.md` 决策树后新增「一类内容一个 skill」规矩（同样／同类内容不进两个 skill，其余 skill 只指针；相关 skill 会挂进对话故复述无意义；仅须脱离归属 skill 独立成立时才复述）。`references/preferences.md` 各节复述工作流／编写规范／枢纽规范的条目改指针，只留本页独有的偏好（建库先问、报告按内容讲、MCP 与插件锁卫生、UI 微文案）；`references/project-norms.md` 人类页与文件语言行改指工作流 § Projects。
- 为何：用户 2026-11-22：不同 skill 里不要有同样的内容和同类内容；非必要不复述；涉及对应 skill 的内容对话里会挂上该 skill。
- 涉及：`references/content-boundaries.md`、`references/preferences.md`、`references/project-norms.md`、`DEVLOG.md`。工作流侧同轮另记。

## 2026-11-22 00:50 +08
- 改了什么：`references/content-boundaries.md` § Decision tree 试金石段后补一行指针：技能还是规则模糊时用工作流程 skill `references/rule-vs-skill.md` § Decision criteria 的两条核心判断（已有技能且条目多→就地迭代；能写成一步步执行步骤→技能，否则规则）。判据正文落在工作流程 skill（该仓另记），本处不复述。
- 为何：用户审定边界草案时补充模糊情形的核心判据。
- 涉及：`references/content-boundaries.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变。

## 2026-11-22 00:35 +08
- 改了什么：新增跨域分派器 `references/content-boundaries.md`：四种家（技能、用户级 AGENTS.md、项目规则、自动记忆——记忆与 Memory 是同一机制的两个作用域）的加载模型表（技能按描述触发挂载、用户级 AGENTS.md 每会话全文注入、项目规则进项目即注入、记忆只注入索引正文按需读），四步决策树（不持久→不记；事实→记忆用户级／项目级，决策语言事实归档案；指令→项目规则／用户级 AGENTS.md／应用专属归属／对应技能，先分类再确认；一句含事实＋指令→拆开各归其家），事实与指令的判别试金石（「我偏好X」是事实、「以后都要X」是指令），冲突优先级（项目内项目规则覆盖技能、技能规则压记忆复述、用户级 AGENTS.md 只管配置目录）。`SKILL.md` 路由表加行、frontmatter 触发词补 内容边界／记到哪／该写进哪个；`references/hub-norms.md` 文件索引加行；`references/cross-reference.md` 新增本文件组并给 memory-norms 组补被引行；两份 README 功能条各加一条。
- 为何：用户 2026-11-21：要在检查技能拟定记忆、AGENTS.md、SKILL、Memory 的边界——用户提出值得记录的内容时能依规则判定写成哪一个，定好给用户看，并说明这几个东西 agent 怎么调用。
- 涉及：`references/content-boundaries.md`（新建）、`SKILL.md`、`references/hub-norms.md`、`references/cross-reference.md`、两份 README、`DEVLOG.md`。草案留本地待用户审。

## 2026-11-22 00:10 +08
- 改了什么：`references/memory-norms.md` § Write 就地补一条「单一归属、不重复记录」：一条事实的完整内容只存一个文件；用户的决策倾向／语言体系事实归用户级档案 user-decision-language-profile，从其他条目吸收（搬移后删源条目或修剪成指针）；索引钩子与档案一行指针是导航不算第二份记录；行为规则归对应 skill。
- 为何：用户 2026-11-21 整理过往记忆进档案时明确「不要重复记录」。配套记忆整理（档案吸收工程选型标准整条、UI 插件兴趣条修剪重叠句）在用户级记忆侧执行。
- 涉及：`references/memory-norms.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变；README 不列规范明细，无需改。

## 2026-11-22 00:02 +08
- 改了什么：`references/skill-authoring.md` § Agent-specific spec file 开头句纠正：分支集与命名从「agent 特定内容、由规格与项目规则承载」改「共用规则，以 `<agent>` 占位写在工作流程 skill § Git workflow」。
- 为何：用户 2026-11-22 纠正：分支机制可以不带 agent 名写成共用规则，不属特定内容；上一轮表述把它推去了特定内容。
- 涉及：`references/skill-authoring.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变。本仓其他未提交改动原样保留、未随本次提交。

## 2026-11-21 23:58 +08
- 改了什么：`references/skill-authoring.md` § Agent-specific spec file 原地迭代：删去指向工作流程 skill 已删 `references/agent-branches.md` 的悬空指针，分支集与命名改「属 agent 特定内容，由该代理的规格与项目自身规则承载」；本节 `<agent>/main` 字面全改通用「基分支」表述；索引行规范改「命名规则＋存放位置（当前代理基分支）」；新增一条规则：专属 spec 文件不写自己在哪个分支，存放位置只由索引行承载。
- 为何：用户 2026-11-21：工作流程 skill 收敛删除 agent-branches.md 后指针悬空；补充指示「agent 专属内容的文件不需要写文件在哪个分支」，按规范落进本节。
- 涉及：`references/skill-authoring.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变。本仓其他未提交改动（memory-norms、preferences 及 DEVLOG 既有未提交条目）原样保留、未随本次提交；hub-norms／rule-norms／sync-on-update 里的 `<agent>/main` 字面本次未动。

## 2026-11-21 23:55 +08
- 改了什么：`references/preferences.md` § Working style 就地补两条偏好：提问卡自带上下文（主题＋一句背景＋问题，冷读卡）、已答过的不再问、开放决策合并一轮卡片（指针到工作流程 skill § Asking the user）；对话出现新信号时自动维护用户级记忆里的决策倾向／语言体系档案 user-decision-language-profile（指针到工作流程 skill § Memory updates）。
- 为何：用户 2026-11-21：「通过记忆记住我的决策倾向、语言体系，每次检测到有可更新的就要更新进去，沟通要高效不要一个问题让我反复重复」。操作规则正文写进工作流程 skill（该仓另记），本页按 § Adding a preference 收录偏好。
- 涉及：`references/preferences.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变；README 只述枢纽职责不列偏好明细，无需改。

## 2026-11-21 23:20 +08
- 改了什么：自动挂载由「常驻」改为「相关内容触发」。frontmatter description 重写：对话创建、修改、审阅或使用任何 agent 相关内容（skill、插件含 customize、MCP 服务器与配置、记忆、项目规则 AGENTS.md/.agents//.mdc、应用规格）时即加载，先检查再动手，挂载后整条对话生效；触发词表补 改skill／编辑skill／写skill／plugin／customize／MCP／AGENTS.md／memory／记忆／写记忆／改记忆。`SKILL.md` Always 首条「Resident + mandatory gate」改「Content-triggered + mandatory gate」；`references/hub-norms.md` 常驻条、`references/sync-on-update.md` 开头常驻声明、`references/skill-authoring.md` § Auto-invocation decision 当前模式表（本 skill 改「条件自动 / 相关内容触发」并记实测依据）、两份 README 怎么用首行与功能条（常驻同步→配套同步）同步。
- 为何：用户 2026-11-21：一整轮编辑 skill／记忆／插件／AGENTS.md 的对话里本 skill 从未自动挂载；先按祈使式常驻重写 description，新对话实测仍不挂——测试对话自述看到了新描述、知道「按规则应首轮加载」但仍未加载，证明常驻式被模型当可选噪声。用户定调：不应常驻触发，应通过相关内容触发。
- 涉及：`SKILL.md`（frontmatter＋Always）、`references/hub-norms.md`、`references/sync-on-update.md`、`references/skill-authoring.md`、`references/rule-norms.md`、两份 README、`DEVLOG.md`；无文件/标题增删（§ Resident 标题语义为「挂载期间的常设职责」，保留），cross-reference 不变。另按用户同日在另一对话定下的分支命名（`agent/<agent>`→`<agent>/main`，见工作流程 skill `references/agent-branches.md`）就地更新本 skill 承载的命名规则：skill-authoring § Agent-specific spec file 三处、rule-norms § Which home／Check list／Must／Must not 四处、sync-on-update 更新时检查条一处、hub-norms 三处。改完另开新对话复测内容触发。

## 2026-11-21 14:30 +08
- 改了什么：新增 skill 必备配套「全中文更新日志」规范。`references/skill-authoring.md`：§ File roles 加 `DEVLOG.md` 行；新增 § Update log（根目录、全中文、最新在前、每条 改了什么/为何/涉及、每次实质更新一条、缺失或非中文两档均 must-fix、旧外文条目就地翻译）；§ Language 表加 `DEVLOG.md` 中文行；§ Synchronize companion files、§ Post-write user brief、§ Prefer static 同步。`references/hub-norms.md`：File index 加行、Human entry 段、配套必备条、语言条、DoD 同步。`references/agent-check.md` Quick 档语言口径与 § Flow 脚本描述同步。`references/preferences.md` skill 形态语言条同步。`references/sync-on-update.md` 配套表加 `DEVLOG.md` 行。`scripts/run_agent_check.py`：`check_skill` 加 DEVLOG 存在与中文检查，英文语言循环豁免 `DEVLOG.md`。本 skill 补建本文件；`jeffrey-agent-config-skill`、`jeffrey-repo-sync-skill` 补建种子日志；`jeffrey-agent-workflow-skill` 英文日志就地转中文并补记当日更新。
- 为何：用户 2026-11-21：skill 除了中文 README.md 其余全英文（README 中英对仍强制必备，经卡片确认维持现状），并再加一个全中文的更新日志。
- 涉及：`references/skill-authoring.md`、`references/hub-norms.md`、`references/agent-check.md`、`references/preferences.md`、`references/sync-on-update.md`、`references/cross-reference.md`、`scripts/run_agent_check.py`、两份 README、`DEVLOG.md`（新建）；舰队其余 skill 的 DEVLOG 补齐与检查另记。
