---
name: academic-ppt
description: "Create, revise or review editable academic presentations from local papers, theses and research materials. For paper talks (论文汇报ppt模板、论文精读、组会、OTPCL 讲解风格), build the explanation and evidence-based narrative before designing slides. For thesis defenses or project reviews, focus on the presenter's contribution and reproducible JavaScript authoring."
---

# Academic PPT

## Choose the task before planning

- **Paper talk / 论文精读与组会汇报** — explain a paper to an audience that has not read it. Use the paper workflow below, including when the request says “论文汇报ppt模板”. Follow the paper's authorship and claims. Answer in the user's language. The Chinese examples illustrate reasoning and layout, and can be translated.
- **Thesis defense / 毕业答辩与项目汇报** — present the speaker's own research or project to a committee. Go to [Defense workflow](#defense-workflow). Use the defense planner, style recipes and CLI for this task.
- Choose by the presentation's purpose. A PDF or a lab meeting can belong to either workflow. For mixed requests, distinguish prior work from the presenter's contributions. Keep targeted edits local and preserve the user's existing file and animation choices.

## Academic writing for both workflows

Read [学术表达与论证](references/academic-writing.md) when drafting or revising content. Remove generic AI phrasing and unsupported praise. Identify the research gap, explain how the intervention changes a decision, and connect each conclusion to a measured comparison. Preserve units, uncertainty and scope. Apply this editorial pass to the explanation, slides and notes, including drafts from the automated defense pipeline.

## 论文汇报ppt模板

论文汇报采用下面的规则。答辩生成器的固定章节、默认 SVG 外框、原生卡片和页内出处规则仅用于答辩。可单独使用仓库内的材料提取、可编辑图形和渲染工具。不要让答辩规划器替代深度讲解、决定汇报顺序或擅自把论文作者的贡献写成汇报者的成果。

### 完整制作的顺序

**回看相关对话与论文原文 → 形成深度讲解文件 → 从讲解文件提炼本次汇报逻辑 → 安排逐页内容与版式 → 制作 PPT 和备注。** 新建整稿或重构讲解逻辑时先读 [从深度讲解到逐页计划](references/paper/story.md)，完成前三步再开始排版。模板只提供视觉参考，不能决定内容顺序和详略。

1. 回看当前对话和可访问的同一论文相关历史，找出用户指定的重点、反复追问、认可的表述、手动删改及最新纠正。只查与本次任务相关的内容。历史不可用时依据本次材料继续。
2. 读论文原文，先在项目目录形成可独立阅读的 `论文简称_论文深度讲解.md`。已有讲解文件先完整阅读并核对，沿用用户认可的解释，补清理解缺口，保护手动修改。讲解文件要说明全文逻辑、技术路线与贡献、机制为什么可能有效、证据边界、局限和汇报重点。译文、大纲、逐页备注和演讲稿各有用途，不能代替这一步。
3. **以讲解文件为汇报的逻辑和文本基础。** 从全文提炼贯穿始终的问题与判断，按听众理解所需的先后关系串联各步。写清每一步解决什么、还缺什么、下一步为何必要。用论文核验事实，用最新反馈决定选材，提炼自然表述。把主线、取舍与逐页计划写进讲解文件末尾或已有制作计划，再开始做页。避免照搬文档目录或把全部细节搬上屏。
4. 若用户要求先看讲解或计划，按指定阶段交付。用户已委托整稿时连续完成，不增加审批步骤。仅调整格式、动画或个别页面时按范围处理，不额外重做整份讲解。用户对文件形式或交付范围有明确要求时遵从。

### 模板和规则的优先级

优先级从高到低为 **用户本次明确要求 → 论文汇报的固定约束 → 本次可用模板中兼容的样式 → 本 Skill 的默认样式**。指定“参考这个模板”本身不代表放宽约束。只有用户明确点名要改变的项目才例外。

1. **有模板就参考。** 先查看本次指定的模板、当前汇报已有页面或项目内明确的模板文件，识别母版、画幅、校徽、页眉、字体、标题位置、版心和典型页结构。兼容部分尽量保留，逐项替换冲突部分。不可编辑的背景含违规装饰时，重建干净背景，避免整页截图继承冲突。无关旧汇报不自动当作本次模板。
2. **没有模板就复现已定风格。** 直接按 [版式与尺寸](references/paper/layout.md) 中的默认方案从空白页排版，按文字规范复现图文比例、字体、颜色、编号、留白与放映节奏。模板只覆盖部分页面时，缺少的页型也按此补齐。不要改用软件默认主题。缺少校徽等素材时留白，不杜撰身份。
3. **局部修订保持范围。** 以最新文件为准，保留其他页面、用户改动、备注和动画。用户指定原文件时在该文件上完成修改。发现范围外冲突只提示。仅在缺少本次任务真正需要的论文或待修改文件时说明缺口。

所有相对路径以本 Skill 的目录为起点。公开版不需要任何历史 PPT、校徽或预览图。以本次提供的材料为准。

### 一直遵守

- 用当前论文核验图表、公式、符号、实验条件、比较口径和数字。注明构造示例，区分论文实测、作者解释、汇报者推演和待验证判断。缺原图不伪造，重绘或整理的数据明示来源与改动。
- 让首次接触该研究的听众看懂。关键术语首次出现就解释。每幅核心图表就近讲清对象、必要的行列或图例、关键发现及其作用。必要解释留在页面，扩展推导、口头衔接和可复核的页码、图表号、公式号与实现来源放演讲备注。
- 主标题、小标题、步骤与说明用简洁陈述，写出具体对象、操作、作用或结果。避免“如何、为什么、能否”等疑问结构。删掉不必要的副标题、出处行、独立注释区、重复导语和页底总结条。避免反复使用“不是……而是……”。
- 浅底正文、表格正文、问答的回答及其续行统一黑色。层级靠对齐、字号、留白、缩进和换行。标题、编号、关键公式用深蓝，少量红色仅强调具体阈值、误判或风险。原图配色按语义保留。
- 内容底色使用浅色直角矩形。去掉内容块左侧和顶部深色装饰条、页顶额外深色块、数字底色、结论卡片与页底进度条。保留编号、页码和有含义的图形。禁用黑灰短引线，改用就近标注、框选、编号、同色高亮。不得用白底白字藏内容。
- 完整汇报设置总目录，各主要章节入口用分目录或融入概览的简短路线说明。单页请求不额外添加目录。所有页右下角统一页码，包括封面、过渡页和结束页。增删重排后同步目录、页码、动画、备注与配套讲稿。

### 默认做法与按需阅读

1. 根据讲解文件中已经确定的主线，按听众与时长分配篇幅。标题优先“章节名称——具体内容”。用每页承担的讲解任务决定图文布局。
2. 方法页读 [方法与公式](references/paper/method.md)。先总体路线，再沿数据流讲关键操作，解释输入、约束、输出和用途。需要时用可复算的小例子。
3. 实验与讨论页读 [实验与局限](references/paper/evidence.md)。先交代条件，再看论文原图原表。每条编号结论尽量一行。独立分析方法依赖的假设、可能的失效过程和可验证的改进。
4. 排版或从零新建时读 [版式与尺寸](references/paper/layout.md)。默认微软雅黑和 Times New Roman，正文黑色、深蓝 #1B3E6F、少量红色 #B03A2E。保留标题、正文、标记及新增表格的可编辑性。
5. 新建或整体修订时读 [放映与讲稿](references/paper/delivery.md)。按每页讲解顺序安排 PowerPoint 原生单击淡入，先给第一组有效信息。备注按页写，独立讲稿按任务需要生成。
6. 交付前对照讲解文件和最新反馈，逐页核对主线、重点、转折、证据及有意删减的内容。按 [复查清单](references/paper/review.md) 核对修改范围，可运行 [只读检查脚本](scripts/check_pptx.py) 辅助定位。优先结合 OfficeCLI、LibreOffice 或 PowerPoint 做增量检查，避免无必要的整稿转图。

### 示例的适用范围

示例只演示如何讲清一个意思。章节名称、页数、布局、实验种类、结论条数、算例、字号及单击次数均可随材料调整。用户明确要求优先。简短汇报合并次要环节，核心方法与支撑主张的证据优先保留。

## Defense workflow

Use this path for the presenter's own thesis or project. Paths are relative to the skill root. Read [the command guide](references/workflow.md) for setup, dependencies and commands. Use the user's language and preserve source traceability.

1. **Intake.** Audit the supplied files with `scripts/build_source_manifest.py` and normalize them with `scripts/normalize_sources.py`. Preserve source identities, headings, tables, images and slide text. Convert legacy Word files through LibreOffice where needed. Resolve material conflicts using [source priority](references/source-priority.md).
2. **Plan.** Read [defense style](references/academic-defense-style.md) and [deck structure](references/deck-structure.md). Use `scripts/plan_deck.py` to draft the narrative. Adapt it to the audience and the student's actual work. Connect each innovation to the problem, method, validation and supported conclusion. Keep other authors' work distinct. Give each page one takeaway, visual evidence and speaker guidance.
3. **Design.** Consult [template selection](references/template-selection.md) and [design recipes](references/design-language-catalog.md). Prefer the premium academic recipe when no specific style fits. Follow [projection and layout guidance](references/page-layout-principles.md) and the [academic adaptations](references/guizang-academic-adaptation.md). Aim for at least 18 px (about 13.5 pt) of editable text. Keep chapter dividers simple.
4. **Build.** Use `scripts/scaffold_deck_workspace.py` and [PptxGenJS helpers](references/pptxgenjs-helpers.md) for editable JavaScript authoring. Use the bundled SVG shells for the master layer and slide-native elements for content. Prefer thesis figures and screenshots, explaining what they show and why they matter. Cite reused visuals on defense slides. Use bundled chart and process layouts when no suitable source image exists. Keep diagram work inside the deck.
5. **Validate.** Use `scripts/validate_deck.py` for rendering, font and overflow checks. Fix unreadable density, clipping and layout problems. Deliver the editable PPTX and rebuildable JS with the plan, source manifest, normalized brief and available previews. Report any checks that could not run.

The one-command defense pipeline is `scripts/run_pipeline.py`. Use `scripts/doctor.py` for environment readiness and `ACADEMIC_PPT_PYTHON` to select an interpreter when needed.
