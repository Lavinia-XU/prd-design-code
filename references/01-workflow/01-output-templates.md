# 输出模板汇总

## 目录

1. [对话框输出边界](#1-对话框输出边界)
2. [对话框主输出模板](#2-对话框主输出模板)
3. [HTML说明书生成模板](#3-html说明书生成模板)
4. [AI Coding指导输出格式](#4-ai-coding指导输出格式)
5. [Coding计划执行模板](#5-coding计划执行模板)

## 1. 对话框输出边界

对话框主体输出只到“页面总览表”为止。阻塞性业务理解问题（业务对象、动作、状态等业务模型理解缺失）在页面拆解前已提出并确认（见 SKILL.md Step 1.5），不推迟到页面总览后；凡第一阶段判断为需要修改的已有页面，必须作为独立行进入页面总览并填写完整导航路径、变更方式、交付方式和本次修改，禁止只在表格外单独提及；页面总览表之后必须先输出设计决策待确认问题并等待用户确认；用户确认后，才生成HTML说明书。页面总览之后的逐页内容不得在对话框展开。

对话框允许输出：

- 需求概括
- 主要用户角色
- 核心场景与功能映射
- 体验目标（3条目标选项与一段画面感，在导航结构前输出，不写入HTML）
- 导航结构
- 页面总览表
- 设计规范补齐清单（默认纳入、可剔除；页面总览后、待确认问题前输出，不写入HTML）
- 待确认问题（设计决策类，页面总览后；阻塞性业务理解问题在页面拆解前输出）
- HTML文件路径和简短说明

对话框禁止展开：

- 逐页设计说明
- 页面内容区块细节
- Demo交互与逻辑规则明细
- 搜索筛选、二次确认、状态规则、极端情况明细
- Mock数据完整规则
- AI Coding完整提示词

以上禁止展开的内容必须写入HTML。需求颗粒度不足时，AI按Product Design、已有代码和常见B端产品模式补齐能保证用户旅程闭环的页面设计：AI可补齐页面展示、信息层级、常规筛选、反馈和边界状态，也可合理补齐字段命名、按钮文案、普通筛选项、常规表格字段等展示与交互细节，不要把这类可合理补齐的细节全部抛给用户确认；AI不得自行补齐业务对象、状态流转、权限、数量限制、审批关系和核心动作等业务事实，此类缺失必须进入待确认问题。影响业务模型理解的问题（业务对象、动作范围、状态定义与流转等）作为业务理解问题在页面拆解前提出，阻塞项须在页面拆解前确认（见 SKILL.md Step 1.5），非阻塞建议确认项记录默认假设后推进；页面总览后必须追加设计决策待确认问题（页面组织、容器、交互方式等，含仍未确认的非阻塞业务理解建议项），控制在10个以内，并只询问会影响整体设计、导航结构、用户旅程闭环、关键业务规则或Coding实现的问题。输出待确认问题后停止，等待用户确认；只有用户确认后才生成HTML说明书。若没有关键待确认问题，明确写“暂无关键待确认问题，按当前页面总览继续生成HTML说明书”，然后可继续生成HTML。

## 2. 对话框主输出模板

```markdown
# <需求名称>设计与编程指导

## 1. 需求概括
<简要概述本需求解决的问题，不限制为一句话>

## 2. 需求理解摘要
<只展示可供用户快速确认的业务理解结果，不输出完整推理过程>

| 角色 | 业务目标 | 业务对象 | 核心动作 | 判断信息 | 结果/状态 |
| ---- | -------- | -------- | -------- | -------- | ---------- |
| <执行角色> | <该角色通过本Demo要达成的业务目标> | <操作/处置/管理的业务对象> | <查看、配置、分配、处置、审核等> | <用户做判断所依赖的关键信息> | <成功/失败/部分成功的结果及状态变化> |

## 3. 主要用户与场景
### 3.1 主要用户角色
| 用户角色 | 岗位职责 | 核心任务 | 在Demo中关注什么 |
| -------- | -------- | -------- | ---------------- |

### 3.2 核心场景与功能映射
| 核心场景 | 用户要完成的任务 | Demo中对应能力 |
| -------- | ---------------- | -------------- |

### 3.3 体验目标

#### 目标选项
- **目标选项 1（偏业务闭环/结果确定性）**：<一句话，说明角色在核心场景中获得的结果确定性，并内嵌A到B对比或度量>
- **目标选项 2（偏用户能力跃迁/独立性）**：<一句话，说明角色从依赖协作/经验转为可独立完成，并内嵌A到B对比或度量>
- **目标选项 3（偏防错确定性/效果感知）**：<一句话，说明角色能更清楚判断、校验或恢复，并内嵌A到B对比或度量>

#### 画面感
<一段话，突出过去卡点、新方案跨越、确定性结果和业务价值；控制在120-180字。>

## 4. Demo 页面总览
### 4.1 导航结构
<从一级菜单到Tab菜单综合展示本次Demo涉及范围，同一菜单只写一次>

### 4.2 页面总览表
| 业务模块 | 页面ID | 页面名称 | 页面类型 | 导航路径 | 变更方式 | 交付方式 | 本次修改 | 页面用途 | 入口方式 | 关键交互 | 初步复用方向 |
| -------- | ------ | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | ------------ |

### 4.3 设计规范补齐清单
<存在设计规范补齐项时输出（匹配 Product Design 或已读取 Common Design）：设计规范声明为需求已建设对象/页面类型固有、必备、默认存在或成对约束能力、需求未提及但默认纳入的补齐项；默认处理为“纳入”，如不需要请告知；无补齐项时写“无”。只在对话框输出，不写入HTML。>

| 序号 | 补齐能力 | 所属对象/页面 | 设计规范来源（含文档锚点） | 默认处理 |
| ---- | -------- | ------------- | ------------------- | -------- |
| 1 | <如：资产适用规则检测> | <如：策略管理页> | <文档锚点> | 纳入 |

### 4.4 待确认问题
| 序号 | 待确认问题 | 影响范围 | 当前默认假设 |
| ---- | ---------- | -------- | ------------ |
| 1 | <只填写关键问题；无关键问题时写“暂无关键待确认问题”> | <导航结构/页面容器/用户旅程/业务规则/Coding实现> | <默认假设> |
```

## 3. HTML说明书生成模板

```markdown
# <需求名称>设计与编程指导

## 1. 需求概括
<简要概述，不限制为一句话>

## 2. 核心用户与场景
### 2.1 主要用户角色
| 用户角色 | 岗位职责 | 核心任务 | 在Demo中关注什么 |
| -------- | -------- | -------- | ---------------- |

### 2.2 核心场景与功能映射
| 核心场景 | 用户要完成的任务 | Demo中对应能力 |
| -------- | ---------------- | -------------- |

## 3. Design Skill 主题设计对账
### 3.1 Theme Sweep
<按已加载 Common Design / 匹配 Product Design 的完整主题目录逐项展示 hit / not-hit / ambiguous 判断、理由与原文依据；无主题能力的 Skill 展示原因>

### 3.2 最终有效主题
<展示 direct / inherit / extend / override 解析结果、最终来源与契约锚点；Product override 时明确被覆盖的 Common Theme>

### 3.3 主题契约与落点
<展示 contractId、来源主题、约束层级、强度、要求、适用条件、处理结果以及页面/区块/Coding落点；locked 不得在下游重新选型>

## 4. Demo 页面总览
### 4.1 导航结构
<从一级菜单到Tab菜单综合展示本次Demo涉及范围，同一菜单只写一次>

### 4.2 页面总览表
| 业务模块 | 页面ID | 页面名称 | 页面类型 | 导航路径 | 变更方式 | 交付方式 | 本次修改 | 页面用途 | 入口方式 | 关键交互 | 初步复用方向 |
| -------- | ------ | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | ------------ |

导航路径填写完整菜单/Tab 路径。变更方式固定使用 `new-page / modify-existing`，交付方式固定使用 `new-page / modify-existing / data-only`，本次修改用一句话说明实际编码范围。凡需要修改的已有页面，无论是否为主需求页面，都必须作为独立行进入页面总览；禁止在表格外使用“关联页面”“非本次页面范围”“另需修改”等自由文本承载开发范围。入口方式填写要求：如果页面从导航菜单或Tab进入，写清完整导航路径；如果功能是页面内轻量入口，必须写清所属主页面、触发按钮和打开容器，例如“在策略管理页工具栏点击设置标签，打开表单抽屉”，不要只写“按钮进入”。页面类型必须来自页面类型决策表中的最终类型，并且该名称必须已存在于实际读取的Common Design、匹配Product Design或已验证代码中；页面类型列必须输出 Common Design 中文页面类型名（如概览表格页、表单抽屉），禁止输出模板 ID（如 page-table-overview）；不得自行创造未被依据定义的模板名称。若无匹配模板，统一使用“自定义页面类型”，并注明继承模板和差异原因。关键交互中如包含AI补齐内容，需要标注`基于页面目标闭环补齐`。初步复用方向仅可写`复用已有页面`、`参考已有框架`、`新增页面`或`待详细设计确认`；具体开发方式、组件和实现差异在HTML页面级AI Coding指导中确定。

### 4.3 待确认问题
以下问题会影响Demo设计和AI Coding准确性，建议优先确认：

| 序号 | 待确认问题 | 影响范围 | 当前默认假设 |
| ---- | ---------- | -------- | ------------ |
| 1 | <只填写关键问题；无关键问题时写“暂无关键待确认问题”> | <导航结构/页面容器/用户旅程/业务规则/Coding实现> | <默认假设> |

### 4.4 下一步
请先确认或修正以上待确认问题。确认后，我会生成HTML设计说明书；逐页设计说明、页面级交互规则、页面级Coding指导、Mock数据和总结性AI Coding完整提示词将写入HTML，左侧目录按页面层级展示。

<!-- 用户确认后再输出：
如果用户确认内容影响导航结构或页面总览，先重新输出：
### 4.1 更新后导航结构
<按用户确认后的菜单、Tab和页面层级重新输出>

### 4.2 更新后页面总览表
| 业务模块 | 页面ID | 页面名称 | 页面类型 | 导航路径 | 变更方式 | 交付方式 | 本次修改 | 页面用途 | 入口方式 | 关键交互 | 初步复用方向 |
| -------- | ------ | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | ------------ |

### HTML设计说明书
- HTML文件：`./.demo/<需求名称>-demo-design-spec.html`，输出目录按输出目录判定规则确定：用户明确指定位置时用指定位置；项目根目录存在可确定的 `.demo/design/{hash}/`（`{hash}` 为真实子目录名）时输出到该目录；其余情况一律输出到项目根目录下的 `.demo/` 文件夹（已存在则直接放入，不存在则主动创建后再放入）。demo-spec JSON 文件与 HTML 同目录同名输出，命名跟随 HTML：`./.demo/<需求名称>-demo-design-spec.json`（与 HTML 只差扩展名，一一配对；禁止固定为 demo-spec.json——不同需求多份说明书并存时固定名会被同名覆盖）。
- 说明：逐页设计说明、页面级Demo交互与逻辑规则、页面级Coding指导、Mock数据和总结性AI Coding完整提示词已写入HTML。左侧目录按页面层级展示，点击切换后右侧展示对应页面内容。

### Coding计划
HTML设计说明书已生成。请先查看HTML页面内容；如果HTML中有需要调整的页面结构、字段、交互、状态或说明内容，可以直接告知修改点，我会先更新并重新生成最新HTML。HTML 说明书是需用户确认的设计产物，确认后我会自动执行代码映射并输出 Coding Plan，随后直接开始 Coding，不再等待额外确认。

- 导航结构：<明确本次开发页面的导航路径，如一级菜单 / 二级菜单 / 三级菜单 / Tab或页面入口；说明新增路由还是复用已有菜单>。
- 全新开发页面：<列出本次AI全新开发的页面ID、页面名称和容器类型>。
- 参考已有页面开发：<列出会参考的已开发页面、代码模块或目录；无则写“暂无”>。
- 复用已有功能点：<列出会复用的组件、表格、筛选、弹窗、抽屉、Mock数据、状态管理、样式或交互模块；不重新开发的范围要写清楚>。
- 新增实现功能点：<列出需要本次新增编码实现的交互、状态、Mock数据或页面逻辑>。
- 开发顺序：<按页面层级列出先后顺序，先父级主页面，再新增、编辑、详情、弹窗或抽屉等子页面>。

如 HTML 说明书无需调整，我将按以上 Coding Plan 自动开始编码。
-->
```

## 4. AI Coding指导输出格式

页面总览之后，将完整设计说明整理为JSON并调用脚本生成HTML。JSON中不写入`questions`字段；待确认问题只在对话框展示。交互与逻辑规则必须整合进对应页面的`sections`区块说明中，例如工具栏、筛选项、字段展示、可点击操作、状态值、表单选项、校验和边界状态；不再使用独立的页面内关键交互章节或全局交互规则页。表格区块的行内操作必须写入`rowActions`数组（每项含`name`/`trigger`/`feedback`等，与`actions`项同构），与工具栏类操作（`actions`）分开声明；`actions` 项可用 `scope: "toolbar"|"row"` 标注归属，未区分时校验器以区块操作总数启发判定行内操作收纳（超过收纳阈值且未声明 `actionOverflow: true` 或说明/线框含"更多"收纳痕迹会被告警，阈值与收纳规则真值以已读取的 Common Design 表格规范为准；区块/页面可用 `actionColumnLimit` 声明实际阈值）。页面拆出表格/概览/树等区块时，该区域规范依据必须先声明并精读（双轨制 RULE-70，本 Skill 不预置规范路径）：在顶层 `designContext.regionBasisDeclarations`（或页面级同名字段）按区块登记 `{ "region": "table|overview|tree|form|filter|steps|detail|nav", "ref": "<当前实际加载的 Common Design / Product Design 规范文档路径>#<锚点>", "source": "common-design|product-design" }`（ref 从运行时实际加载目录取，识别枚举见注册表 regionReadingContract，wireframe 模板骨架区域不触发）；每条声明的 ref 须在 `designContext.readLedger` 以锚点级 `status=read` 命中（`#*` 整篇已读覆盖任意锚点），声明缺失（REGION_BASIS_UNDECLARED）或未精读命中（REGION_BASIS_UNREAD）均会被告警（详见 04-demo-output-spec.md 11.35 RULE-70）。每个页面对象必须写入`restoreRequirement`字段，描述页面骨架组件，例如标题栏、筛选区、表格、分页、弹窗、抽屉等（骨架组件优先取匹配 Product Design 页面模板或 Component 层已登记的业务封装，未登记时取 Common Design 页面模板推荐组件），不负责罗列全部字段组件；Pattern 层算出的组件结论（如 `component_requirements`）必须写入 `componentContract.patternComponents`，不得遗留在 Pattern 层。每个页面对象必须写入`wireframe`字段，用ASCII线框图表达页面标题栏、内容区、关键元素和底部操作（例外：与其他页面声明共用线框的页面按 4.2.1 不写 `wireframe`，改声明 `wireframeSharedWith` + `wireframeDiff`）；wireframe.ascii 必须严格按所选页面模板（匹配Product Design声明了页面模板时按其模板，否则按Common Design模板）的布局结构绘制出模板必需区域的布局痕迹（标题栏、筛选区、表格、分页、底部操作区等），只允许替换文案并完善内容区中的具体内容，禁止调整模板布局结构、区块顺序、容器形态或新增模板不存在的区域；页面模板来源必须判定并登记：匹配 Product Design 声明该页模板 override 时按 Product Design 页面模板且直接采用其定义的模板 ID 与中文名（`templateContract.templateId` 写 PD 模板 ID、页面 `type` 写 PD 模板中文名、`templateContract.templateBase=product` 并填写 `productTemplateRef` 指向 Product Design 模板文档原文锚点，格式`<文档路径>#<章节/模板条目>`；PD override 模板视为注册表新增模板，不再保留 Common Design 底层 ID），否则按 Common Design 页面模板（`templateBase=common`）；判定与结构依据由主设计者基于模板文档原文精读得出并登记到 `codingGuide.designReferences`，禁止仅凭 Reference Index、摘要或他方转述确定模板结构、必需区域、区域顺序或 footer 契约；禁止用一句话或几个字代替线框图，否则被 RULE-32 阻断；regions 声明的内容性区域在 ascii 中无绘制痕迹时触发 RULE-33 提示；必要时写入`wireframeNote`字段说明容器关系、Tab层级或固定底部栏。底部操作区必须继承已读取Common Design页面模板中的容器规则，`wireframe`与`footerActions`中的对齐方式、按钮顺序和规则来源必须一致，不得无依据左右分置按钮；模板声明 footer 对齐（如弹窗类 right、抽屉/表单类 left）时，ascii 底部按钮必须画在对应一侧（弹窗主次按钮整体靠右、抽屉整体靠左），画偏对侧会被 RULE-60 阻断（error，详见 04-demo-output-spec.md 11.25）；平铺筛选项（非高级搜索）从左到右固定为「时间/日期范围 -> 下拉选择类 -> 搜索框（关键字输入）」，搜索框固定最右、不得画在首位或中间，画反会被 RULE-61 告警（warning，详见 04-demo-output-spec.md 11.26；PRD/Product Design 指定其他顺序时在页面 filterOrderOverride 声明）；筛选区所有筛选组件一律不画前置标签，条件/范围语义并入组件内（选择框条件名进默认选项文案 `[全部账号状态]`、输入框搜索范围进 placeholder 语义 `[搜索用户名/显示名]`、日期时间范围显示默认范围即可 `[最近7天 ~ 今天]`；禁止 `账号状态[全部]` 标签形态，"筛选："仅是行前缀不是组件 label；展示约定真值以已读取 Common Design 筛选区/选择框规范为准，详见 04-demo-output-spec.md 11.39）。树区域（左树表格页等）：树组件**全局操作**统一画在组件标题栏右侧（`│ 组织结构树        [+] [···] │`，多操作收进"更多"图标），禁止在树组件底部绘制操作按钮行；**节点级操作**（新增子组/编辑/删除等）为组件自带效果（单行最右侧"更多"图标收纳），线框图不画，写进树区域内容区描述即可，不构成操作缺失（操作信息承载在内容区描述与操作表）；操作位置真值以已读取 Common Design 树组件规范为准，详见 04-demo-output-spec.md 11.39。按钮顺序、对齐方式与布局细节一律以已读取 Common Design 页面模板及模板注册表为准，本 Skill 不保存按钮顺序细节。若页面属于分层Tabs页标题，wireframe中的Tab必须与页面标题同一行展示，不得单独下沉为内容区Tab。若页面存在多个内容切换Tab，`wireframe`应按每个Tab分别绘制对应内容区块的线框图，不要只输出一个总线框图；如果页面同时存在步骤条等内容切换控件，也按同样方式处理，按每个步骤分别绘制对应内容区块的线框图。生成HTML说明书前必须执行页面类型一致性自检：`pages`里的页面类型、页面名称和页面层级必须与页面总览一致；若用户未明确要求修改，不得擅自更改页面类型、页面结构或页面名称。表单承载页（配置表单页、下钻步骤条配置页的表单步骤、表单弹窗、表单抽屉，或含表单配置区块的页面）的表单布局（对齐方式、排列方式、label与组件关系等）一律以已读取 Common Design 表单规范及模板注册表为准，本 Skill 不保存表单布局细节：表单配置项必须单列（每行一个配置项、label 在左控件在右且水平同一行），且表单布局依据必须锚点级登记到 `codingGuide.designReferences` 并在 `readLedger` 命中 `status=read`；线框违反单列口径（一行多配置项、label 与控件不同行）或依据未登记/未精读会被 RULE-57 告警（warning，详见 04-demo-output-spec.md 11.22，表单单列适用于所有含表单配置的页面，不限于配置类页面）；例外：绑定条件、映射规则等动态表单列表/行内可编辑表格（IxProFormList）本就是“一行一个对象、一行多列”，区块声明 `formList: true`（或页面 `formListBlocks` 登记区块名）即可豁免单列口径，未声明时同行多字段且带行内删除/移除标记也会自动豁免。若页面引用Product Design或已有代码中的功能点实现，页面内容区只简要描述功能点入口、触发效果、展示规则和校验规则，并在页面内`codingGuide.designReferences`和`codingGuide.implementationNotes`中补充关联说明和编码指引。页面内`codingGuide.designReferences`登记本页设计决策的知识来源，每项包含`source`与`ref`：`source`取值`common-design` / `product-design` / `code` / `ai-fill`；`common-design` / `product-design` 的`ref`必须为精确锚点`<文档路径>#<章节/模板条目>`（如"common-design/references/02-template/01-page-types.md#page-table-overview"），且对应文档必须在顶层`designContext.readLedger`中登记为`status: read`；`code` / `ai-fill` 的`ref`为来源标识（如"已验证代码: src/pages/event-analysis/index.vue"、"AI 补齐: 自动补齐筛选项"）。声称引用 Product Design 或 Common Design 的页面必须在此登记对应来源（缺失以 RULE-40 阻断），无来源的设计决策须标记为 `ai-fill`；仅凭索引 / 摘要（`index-only`）的文档不得作为依据，未读引用或仅索引引用以 RULE-43 阻断。若需求没有明确筛选条件，页面JSON中的查询区与筛选区说明也必须写明AI的自动补齐结果，包括补充了哪些字段、采用什么控件以及补齐依据。筛选区必须写明使用一个高级搜索组件还是多个独立组件组合（组件名来源：匹配 Product Design 且其 Component 层已登记该业务封装时以其为准，否则以已读取 Common Design 组件映射表为准；Product Design 已登记的 Component Reference 优先于 Common Design 通用组件）；多个独立组件时，`filterComponent`和`filterComponentDescription`中统一说明各独立组件名称，筛选字段表格不再单独标注iDux组件名称。若筛选项较多或需要组合管理，wireframe 和 sections 中只写“高级搜索框”整体组件，不展开外观，但仍需在高级搜索配置说明和`filterFields`中列出字段和筛选方式。**混合筛选（日期时间范围筛选组件 + 高级搜索组件并存）**：页面或筛选区区块声明 `filterMode: "mixed"` 并在 `filterComponent` 写清两组件并存（如 `日期时间范围筛选 + IxProSearch`）；独立的日期时间范围筛选按独立筛选组件正常说明（组件名、选项范围、默认值）与线框绘制（与高级搜索组件并列），高级搜索组件内部筛选项仍只写筛选方式、不展开组件名与外观，线框禁止把其内部筛选项再平铺（违反仍触发 RULE-46）；混合模式下平铺筛选顺序校验 RULE-61 不适用。表单字段`formFields`必须在组件类型右侧写`iduxComponent`，内容键固定为`rules`（选项/规则：选项枚举、必填、长度与格式校验等）与`tips`（提示信息或联动关系）；表单字段禁止写`options`/`description`，这两个键在表单区不会被渲染，写了会导致HTML“选项/规则”与“提示信息或联动关系”列静默空白（RULE-41阻断）。表单字段的`component`键（组件类型列，控件交互形态大类）通常无需手填——HTML生成器按`iduxComponent`自动推导填充（如IxInput→输入框、IxSelect→下拉），显式填写时以显式值为准；PD业务封装中文名直接按组件名展示，未收录英文组件留空。筛选字段`filterFields`的内容键为`options`（选项范围）与`description`（说明），禁止写`rules`/`tips`；表格字段`tableFields`/`columns`的内容键为`display`（展示形式）与`description`（说明），禁止写`rules`/`tips`/`options`。字段形态键对照见references/01-workflow/04-demo-output-spec.md“字段形态键对照（RULE-41）”。表格字段`tableFields`必须写`iduxComponent`，普通文本/数字可留空，标签、链接按钮、状态徽标、操作按钮等非普通文本必须标注组件名称。当某组件在已读取的 Common Design 组件映射中登记了多种形态时（如 IxTag 的多种标签样式、IxSelect 下拉面板的搜索/新增/树/分组、单选/多选的 radio/卡片等，**具体以 Common Design 为准，本 Skill 不内置形态目录**），表单字段 `formFields`、表格字段 `tableFields`/`columns`（必要时筛选字段 `filterFields`）必须额外写 `iduxComponentForm` 声明本页选用的那一种形态；单形态或普通文本组件留空即可。Common Design / Product Design 表格规范明确登记了列展示顺序、默认显示/隐藏、固定到列首/列尾要求时，tableFields 字段补填列属性三键：`order`（展示顺序，非负数字）、`columnVisible`（`show`\|`hidden`）、`columnFixed`（`left`\|`right`）（如 PD 要求"序号列默认隐藏，多选/序号/等级/名称默认固定到列首"时序号列写 `columnVisible: "hidden"`、各列写 `columnFixed: "left"` 与 `order`）；**仅在已读取规范明确要求时填写**（来源随 RULE-70 表格区域依据链保证），规范未要求的列禁止编造、不写这些键；生成器在表格字段表"组件编号"右侧以独立「列属性」列聚合展示（形如 `顺序 1 · 固定列首`），未声明留空；线框 ascii 表头画默认态，`columnVisible: "hidden"` 的列不画进表头行；取值非法（INVALID_COLUMN_ATTR）或同区块 order 重复（COLUMN_ORDER_CONFLICT）会被 RULE-72 告警。下拉/选择类字段若多形态，应先把该组件在 Common Design 中的形态候选登记到 `formCandidates`（数组），再从中选定 `iduxComponentForm`。形态来源分两层：**命名/枚举真值**取已读取的 Common Design 组件映射 `common-design/references/05-components/idux-component-map.md`（按组件锚点），命中匹配的 Product Design 已登记业务封装时以其为准；**选择依据真值**取 Common Design widget patterns `common-design/references/03-patterns/03-widget-patterns/`（按“目录级索引 `#*` 定位命中控件对应文件 + 精读其判定小节”读取，Product Design 侧 pattern 文档同等可用），依据须锚点级登记到页面 `codingGuide.designReferences` 且在 `designContext.readLedger` 命中 `status: read`。声明了多个候选却未选形态、所选形态不在候选内、缺组件映射依据、缺 widget pattern 选择依据（或依据未精读命中），会被 RULE-54 分别以 `COMPONENT_FORM_MISSING` / `COMPONENT_FORM_UNKNOWN` / `COMPONENT_FORM_SOURCE_UNREAD` / `COMPONENT_FORM_RULE_UNREAD` 告警（均 warning，不阻断），依据未读同时触发 RULE-43 阻断。为防"有编号的形态漏写编号"，读取 Common Design 组件映射后按本页实际用到的组件声明 `componentVariantCoverage`（顶层 `designContext` 或页面级：键=组件名，值=映射表中登记了变体编号的形态名数组，空数组=该组件无编号登记；如 `{"IxTag": ["深色标签"], "IxButton": []}`），校验器对已选形态字段做存在性对账：清单内形态未填编号给 `COMPONENT_VARIANT_COVER_MISSING`、声明无编号却填了给 `COMPONENT_VARIANT_COVER_UNEXPECTED`、结构非法给 `COMPONENT_VARIANT_COVER_INVALID`（均 warning，RULE-73，详见 04-demo-output-spec.md 11.40）；未声明时回退既有判定链启发式。HTML 生成器会把 `iduxComponentForm` 并入既有“iDux组件名称”列展示（形如 `IxTag（深色标签）`），不新增列。需求或规范中明确列出的字段（表格列、表单项、筛选项、详情描述字段、配置项等）必须全部被设计承载：逐项落入对应区块的字段数组（`tableFields`/`formFields`/`filterFields`/`cardFields`/`fields`等），或经设计手法合并承载时在页面 `mergedFields` 登记合并声明（覆盖是**包含关系**而非一一对应——需求配置项不一定一一映射为界面配置项，如国家/地区/省份/城市可合并为"地理位置"级联配置、周期类型/每周几/时间可合并为"执行周期"复合配置；每项写 `into`（合并去向字段名或字段名数组，须真实存在于本页面字段数组）与 `note`（合并手法说明），禁止静默过滤或仅简述）；页面对象应写入`requirementFieldNames`（需求/规范明确要求的字段名数组）、`excludedFields`（字段名到排除原因的映射，语义是"不展示"，与合并承载互斥）与`mergedFields`（字段名到合并声明的映射），未被承载的需求字段会被 RULE-36 阻断（详见 04-demo-output-spec.md 11.37）。带固定选项的下拉/选择类字段（表单下拉、筛选下拉、单选、多选等）必须把需求文档中的选项**逐项完整列出**，禁止用“等/例如/如：/…”只举例（否则Coding会照抄示例漏掉选项）；页面对象应写入`requirementOptionSets`（字段名到完整选项列表的声明，格式见references/01-workflow/04-demo-output-spec.md第11.13节），声明选项未全部落入表单`rules`或筛选`options`单元格会被 RULE-48 阻断，未声明选项集的选择类字段出现截断标记会被 RULE-48 告警。需求源枚举表含分组/层级列时，`requirementOptionSets` 须声明 `dimension`（`group`/`hierarchy`）或 `sourceColumns`（≥2 列自动视为分组），并在选项单元格保留该维度（“组名：选项A/选项B”或“父级 → 子级”），压平为单层列表会被 RULE-48 以 OPTION_DIMENSION_LOST 告警；承载该维度的控件形态不在本处判定，按 RULE-54 依 Common Design widget patterns（`03-patterns/03-widget-patterns/`）判定并锚点级登记依据（见references/01-workflow/04-demo-output-spec.md第11.19节）。详情类页面（详情抽屉/下钻详情页/详情弹窗）顶部概览卡片/对象摘要已展示的字段（如名称、状态、描述等），不得在其下方详情描述列表重复展示（避免同一字段如启用状态在多处重复堆叠）；页面对象应写入`detailSummaryFields`（概览卡片/对象摘要已展示字段名数组，格式见references/01-workflow/04-demo-output-spec.md第11.14节），该字段又在描述列表重复会被 RULE-49 告警，确需有意重复时用`detailDedupExempt`（字段名到原因）声明豁免；历史/日志/操作记录类区块与表格字段不参与去重。概览卡片/对象摘要区块已承载的对象级操作（编辑/重启/删除等）也不得在底部按钮栏（`footerActions`）重复出现，按操作名同义归一比较（编辑/修改、重启/重新启动、删除/移除等），必要时以 `detailActionDedupExempt`（操作名到原因）声明豁免；底部按钮栏只保留页面级动作（关闭/上一个/下一个/取消/确定）（RULE-58）。按钮/可点击操作必须改为表格输出（列固定为操作、触发方式、使用组件、文案或字段、Demo反馈、来源）：没有二次确认的操作直接写明交互行为，涉及二次确认或局部面板（小到不足以单独画线框图）的操作必须写清使用组件与文案/字段；高影响操作（删除、禁用、重启、业务下线、批量处置、未保存离开等，支持 spec 级/页面级 `actionRules` 扩展与豁免）必须写清二次确认文案，否则被 RULE-50 阻断；二次确认提示推荐用 `confirmMessage` 两段式结构分写主/辅信息——`primary`（主信息，触发动作的核心问句，必填，如"确认删除已选的 PE 吗？"）+ `secondary`（辅助信息，后果说明与操作提醒，选填，如"删除后，数据不可恢复，请谨慎操作。"），结构对应 Common Design 提示组件的主辅信息展示契约，具体文案与结构真值以已读取的 CD 提示组件规范为准（本 Skill 不决定文案），声明 confirmMessage 但 primary 为空会被 INVALID_CONFIRM_MESSAGE 阻断，旧写法（text 整句）仍合法；组件与文案禁止 AI 自拟，须优先取自 Product Design、其次 Common Design 的 pattern（Product Design 优先于 Common Design），并在行内 `source`（设计库来源还须给出 `sourceRef` 锚点）登记来源，否则 RULE-50 告警；区块 `actions` 兼容旧的字符串写法。行字段、校验项与示例见references/01-workflow/04-demo-output-spec.md第11.15节。总结性Coding指导写入顶层`codingGuide`，页面级Coding指导写入页面内`codingGuide`。页面层级通过 `pages` 数组平铺全部页面（含弹窗、抽屉）表达；父页面的`children`只写子容器 ID（字符串）用于标注归属，禁止在 children 内嵌完整页面对象（RULE-35 阻断）。每个页面必须写入`navigation`对象，用`primary`、`secondary`、`tertiary`、`tab`分别表示一级导航、二级导航、三级导航和Tab页面；没有对应层级时填空字符串，禁止只用`/`拼接路径。`navigation`表示页面所属菜单或Tab位置，不表示当前功能子页面名称；新增、编辑、详情、弹窗、抽屉等由主页面操作进入的非菜单页面，必须继承所属主页面的`navigation`，不要把“新增xx”“编辑xx”“xx详情”写进导航位置。HTML中的目录开发要求必须写入Coding指导：左侧目录只用于切换页面内容，Coding时不要使用URL hash定位锚点开发目录；该要求属于HTML生成规范，不属于产品Coding实现规范。

已有页面增量修改是完整线框规则的条件式例外：页面对象声明 `changeMode: "modify-existing"` 与 `changeScope` 后，仍须保留所选模板的完整容器骨架、区域顺序和关键操作，但未变区域只在原位置画 `【保留原有页面内容，不修改】`，不展开内部细节；新增区域完整绘制并标 `【本次新增：<名称>】`；修改已有区块时整块绘制并标 `【本次修改：<区块名>】`。HTML 生成器会将同一 `changeScope` 分别展示在“页面内容区块”和“页面级 AI Coding指导”，避免两处边界漂移（RULE-74）。

### 4.1 脚本调用

```shell
python scripts/generate_demo_spec_html.py --input ./.demo/<需求名称>-demo-design-spec.json --output ./.demo/<需求名称>-demo-design-spec.html

注意：`--output` 按输出目录判定规则确定：存在可确定的 `.demo/design/{hash}/` 时写成该目录下的文件路径；其余情况写成项目根目录下 `.demo/` 文件夹内的文件路径（`.demo/` 不存在时先创建）；用户明确指定其他位置时按用户指定路径输出。
```

### 4.2 JSON结构

同步声明：示例 JSON 中的组件名（如 IxTable、IxPagination、IxProSearch 等）与页面类型名仅为格式示例，实际组件名、页面类型与用法优先取匹配 Product Design 的 Component 层已登记业务封装，未登记时以已读取 Common Design 组件映射表及页面模板为准（Product Design 已登记的 Component Reference 优先于 Common Design 通用组件）；对应 Design Skill 更新后以其为准，本 Skill 不保存组件映射清单。同理，示例 JSON 中出现的 `common-design/...`、`product-design/...` 文档路径均为示例占位，实际输出必须替换为当前任务真实加载的 Design Skill 文档路径与章节锚点，且路径须与该 Skill 的真实目录一致（路径写错会触发 RULE-43 `DESIGN_REF_UNREAD` 阻断）。

概览区块形态契约（RULE-69）：概览表格页与概览左树表格页的概览区在 Common Design 中定义了多种形态（数字统计型/饼图/折线图/条形图等），概览区块必须声明 `overviewStyle`（形态值取注册表 `overviewVariants.styles` 的 id：stat-number/pie-chart/line-chart/bar-chart，形态枚举以精读 Common Design 模板文档原文为准）与 `overviewMetrics`（指标数组，每项含 name/display/iduxComponent/description；图表形态在此声明维度与图例）；线框图概览区按声明形态绘制可辨识痕迹——统计型画"指标名+数字"统计卡行，图表形态画"图表占位框+形态标注"（如 `[饼图：风险等级分布]`），只画空卡片框会被 OVERVIEW_CHART_STYLE_NOT_DRAWN 告警。详细判定见 04-demo-output-spec.md 11.34。

视觉增强契约（RULE-75）：信息设计完成后，由 AI 根据指标、状态、趋势、流程、进度、证据、关系、前后变化和用户判断目标决定是否增强视觉表达，不要求用户预先提供视觉手法。基础页面默认 `standard`；概览区或丰富型详情可在页面对象声明 `visualDesign`，以 `targets[].sectionId` 精确指向需要增强的区块，整页增强使用 `page`。增强目标须含 `reason`、`informationTraits`、`visualIntent`、`selectedExpression`、`dataMapping`，并在 `codingGuide.visualImplementationRules` 承接实现边界；HTML 将局部视觉方案就近渲染在对应内容区块，不影响其他标准区块。`overviewStyle` / `overviewMetrics` 继续作为基础形态契约，不被视觉增强替代。详细字段、样例和校验见 04-demo-output-spec.md 11.42。

单对象详情概览卡片契约（RULE-76）：所选模板在注册表声明 `detailSummaryCard` 时，必须在对象摘要区块内声明同名对象，映射 `IxCard` 的图标、对象名称标题、辅助信息字段和右侧操作位置；操作内容继续使用区块 `actions`，不在卡片对象中复制。线框必须画出独立卡片及“左侧图标 + 标题首行 + 辅助信息次行 + 右侧操作”，禁止压平成一行“对象摘要：xxx”。该结构是 Common Design 强结构资产，不属于 `visualDesign` 自由增强；日志详情抽屉等注册表未声明该契约的模板默认不触发。详细字段与校验见 04-demo-output-spec.md 11.43。

顶层必须写入`requirementUnderstanding`（status/inputType/tasks/businessObjects/confirmedFacts/designInferences/gaps，完整固定结构见 SKILL.md Step 1.5，含 actors/goals/aiFillItems 等）；每个页面对象必须写入`taskRefs`（关联业务任务ID数组）、`businessObject`（本页承载的核心业务对象）与`pageDecisionPurpose`（本页帮助用户完成的关键判断或决策）；每个内容区块必须写入`informationPurpose`（该区块支撑用户哪项判断）与`decisionPoint`（用户在该区块需要做的决策点或触发的动作分支，无则填空字符串）。校验信息层级是否服务于用户任务时，以页面 taskRefs/businessObject/pageDecisionPurpose 与区块 informationPurpose/decisionPoint 的对应关系为准，而不是只检查字段有没有写全；示例 JSON 仅为字段形态示范，每个页面与每个内容区块都必须带这些字段。

同时必须在顶层写入 `requirementCoverage`，作为需求原文到页面/区块的逐项落位账本。HTML 总览会把它渲染为“需求项落位清单”，后续 Coding Skill 必须先读此清单再读页面开发项。`surfaceType` 固定使用 `new-page / existing-page / existing-tab / existing-section / existing-component / entry-only`；`deliveryMode` 固定使用 `new-page / modify-existing / entry-only / data-only / excluded`。已有页面/Tab/区块/组件必须填写 `existingPageIdentityRef` 或由目标页面直接提供 `existingPageIdentity`，不能只用中文名称判断。`modify-existing / data-only` 条目指向的页面还必须作为独立行出现在 `overview.pageOverview`，该行填写 `navigationPath`、`changeMode=modify-existing`、`deliveryMode` 与 `changeSummary`；表格外的自由文本不能替代总览行。

只要加载 Common Design 或匹配 Product Design，`designContext` 还必须写入统一的 `themeResolution` 与 `themeContracts`。`themeResolution.catalogs` 对每个已加载 Skill 保存完整 Theme Index 快照，`sweep` 对每个目录候选逐项判断，`effectiveThemes` 再解析 direct/inherit/extend/override；Product Theme 覆盖 Common Theme 时，被覆盖项保留在 sweep 并登记 `disposition=overridden` 与 `overriddenBy`。`themeContracts` 按主题原文逐条登记，不得用一条自由文本概括整个主题；Product Theme 声明的 locked 下游契约必须直接落入页面、区块和 Coding 项，不能再被 Template / Pattern / Feature / Component / Copy 改选。HTML 生成顺序固定为“需求概括与场景 -> Design Skill 主题设计对账 -> 页面总览表 -> 需求项落位清单 -> 总览 Coding 指导”，确保页面清单和 Coding 均以前置主题契约为输入。

```json
{
  "title": "数据防泄密事件分析需求设计说明书",
  "designContext": {
    "commonDesign": {"skillId": "common-design", "read": true},
    "productDesign": {"matched": true, "skillId": "<product-design-skill-id>", "coverage": [{"capability": "theme", "relation": "extend", "appliesTo": []}]},
    "readLedger": [
      {"ref": "common-design/<theme-index-path>#<主题目录锚点>", "status": "read"},
      {"ref": "common-design/<theme-document-path>#<适用场景锚点>", "status": "read"},
      {"ref": "common-design/<theme-document-path>#<输出契约锚点>", "status": "read"},
      {"ref": "<product-design theme-index-path>#<主题目录锚点>", "status": "read"},
      {"ref": "<product-design theme-document-path>#<适用场景锚点>", "status": "read"},
      {"ref": "<product-design theme-document-path>#<输出契约锚点>", "status": "read"},
      {"ref": "common-design/references/02-template/01-page-types.md#page-table-overview", "status": "read"},
      {"ref": "<product-design 文档路径>#*", "status": "read"},
      {"ref": "product-design/SKILL.md#*", "status": "index-only"}
    ],
    "themeResolution": {
      "status": "resolved",
      "catalogs": [
        {
          "skillId": "common-design",
          "skillType": "common-design",
          "indexRef": "common-design/<theme-index-path>#<主题目录锚点>",
          "themes": [
            {"themeId": "<common-theme-id>", "name": "<Common主题名称>", "reference": "common-design/<theme-document-path>#<适用场景锚点>"}
          ]
        },
        {
          "skillId": "<product-design-skill-id>",
          "skillType": "product-design",
          "indexRef": "<product-design theme-index-path>#<主题目录锚点>",
          "themes": [
            {"themeId": "<product-theme-id>", "name": "<Product主题名称>", "reference": "<product-design theme-document-path>#<适用场景锚点>"}
          ]
        }
      ],
      "sweep": [
        {"skillId": "common-design", "themeId": "<common-theme-id>", "decision": "hit", "reason": "<需求命中理由>", "evidenceRef": "common-design/<theme-document-path>#<适用场景锚点>"},
        {"skillId": "<product-design-skill-id>", "themeId": "<product-theme-id>", "decision": "hit", "reason": "<产品主题命中理由>", "evidenceRef": "<product-design theme-document-path>#<适用场景锚点>"}
      ],
      "effectiveThemes": [
        {"themeId": "<common-theme-id>", "sourceSkillId": "common-design", "sourceType": "common-design", "relation": "direct", "contractRef": "common-design/<theme-document-path>#<输出契约锚点>"},
        {"themeId": "<product-theme-id>", "sourceSkillId": "<product-design-skill-id>", "sourceType": "product-design", "relation": "extend", "contractRef": "<product-design theme-document-path>#<输出契约锚点>"}
      ]
    },
    "themeContracts": [
      {
        "contractId": "THEME-C01",
        "themeId": "<common-theme-id>",
        "sourceSkillId": "common-design",
        "sourceType": "common-design",
        "sourceRef": "common-design/<theme-document-path>#<输出契约锚点>",
        "layer": "page-composition",
        "strength": "required",
        "requirement": "<Common Theme要求的页面组合或区块>",
        "condition": "",
        "conditionResult": "",
        "disposition": "applied",
        "landingRefs": ["P001#概览统计区"],
        "decisionSource": "theme",
        "reason": "",
        "prohibitedPatterns": []
      },
      {
        "contractId": "THEME-P01",
        "themeId": "<product-theme-id>",
        "sourceSkillId": "<product-design-skill-id>",
        "sourceType": "product-design",
        "sourceRef": "<product-design theme-document-path>#<输出契约锚点>",
        "layer": "component",
        "strength": "locked",
        "requirement": "<Product Theme锁定的下游组件方案>",
        "condition": "",
        "conditionResult": "",
        "disposition": "applied",
        "landingRefs": ["P01-C01"],
        "decisionSource": "theme",
        "reason": "",
        "prohibitedPatterns": []
      }
    ]
  },
  "requirementUnderstanding": {
    "status": "resolved",
    "inputType": "narrative",
    "tasks": [
      {"id": "T01", "actor": "安全运维人员", "trigger": "收到事件上报或识别到高风险事件", "object": "事件", "action": "查看并处置", "preconditions": [], "requiredInformation": ["风险等级", "事件详情"], "outcome": "事件完成处置", "nextState": "已处置", "exceptions": ["处置失败时展示失败原因"]}
    ],
    "businessObjects": ["事件"],
    "confirmedFacts": ["用户需要查看并处置安全事件"],
    "designInferences": ["事件列表应展示风险等级和发现时间以支持处置判断"],
    "gaps": []
  },
  "requirementCoverage": [
    {
      "id": "REQ-01",
      "requirement": "提供事件列表以支持查看、筛选和处置",
      "surfaceType": "new-page",
      "deliveryMode": "new-page",
      "targetPageId": "P001",
      "targetSectionId": "",
      "existingPageIdentityRef": "",
      "landingRefs": ["P001#event-list"],
      "reason": "事件分析主任务由独立页面承载"
    }
  ],
  "overview": {
    "summary": "本Demo用于展示事件分析、筛选定位、详情查看和处置闭环。",
    "pageOverview": [
      {"module": "事件分析", "id": "P001", "name": "事件列表", "type": "概览表格页", "containerType": "page", "navigationPath": "数据安全 / 数据防泄密 / 事件分析", "changeMode": "new-page", "deliveryMode": "new-page", "changeSummary": "新增事件列表及筛选处置能力", "purpose": "查看和筛选事件", "entry": "菜单进入", "interaction": "查看详情、处置、导出", "designSource": "通用设计Skill", "codingMode": "全新开发"}
    ]
  },
  "navigation": [
    {"label": "数据安全", "children": [{"label": "数据防泄密", "children": [{"label": "事件分析"}]}]}
  ],
  "pages": [
    {
      "id": "P001",
      "name": "事件列表",
      "type": "概览表格页",
      "containerType": "page",
      "navigation": {"primary": "数据安全", "secondary": "数据防泄密", "tertiary": "事件分析", "tab": ""},
      "purpose": "帮助安全运维人员查看事件概览并筛选定位风险事件。",
      "taskRefs": ["T01"],
      "businessObject": "事件",
      "pageDecisionPurpose": "帮助用户识别风险并选择处置动作",
      "requirementOptionSets": [
        {"field": "风险等级", "options": ["高", "中", "低"], "source": "requirement"},
        {"field": "发现时间", "options": ["最近7天", "最近30天", "自定义"], "source": "requirement"},
        {"field": "生效范围", "dimension": "group", "sourceColumns": ["终端组", "终端"],
         "options": ["全部终端", "终端组A", "终端1", "终端组B", "终端2"], "source": "requirement"}
      ],
      "layout": "上方概览统计区 + 下方筛选表格区。",
      "operations": [
        {"id": "P001-OP01", "action": "delete", "label": "删除", "trigger": "行内操作", "confirm": true, "confirmConfig": {"title": "确认删除该事件？", "level": "danger"}},
        {"id": "P001-OP02", "action": "refresh", "label": "刷新", "trigger": "页头"}
      ],
      "templateContract": {
        "templateId": "page-table-overview",
        "baseTemplateId": "",
        "templateBase": "common",
        "productTemplateRef": "",
        "navigationType": "left-shaped",
        "navigationTypeStatus": "assumed",
        "navigationTypeSource": "AI补齐",
        "navigationTypeNote": "概览表格页无明确导航依据时默认左侧菜单结构",
        "templateSource": "common-design/references/02-template/01-page-types.md#page-table-overview",
        "requiredRegions": ["global-navigation", "title-bar", "overview", "filter", "toolbar", "table", "pagination"],
        "optionalRegions": [],
        "regionOrder": ["global-navigation", "title-bar", "overview", "filter", "toolbar", "table", "pagination"],
        "footerContract": {"required": false, "alignment": "", "buttonOrder": []},
        "componentContract": {"overview": ["IxCard"], "table": ["IxTable"], "pagination": ["IxPagination"]},
        "wireframeContract": {"variantsRequired": false},
        "override": {"enabled": false, "source": "", "reason": "", "affectedRules": []}
      },
      "restoreRequirement": {"description": "按Common Design概览表格页（模板 ID：page-table-overview）还原页面骨架，组件信息来自页面模板推荐组件；页面模板被 Product Design 声明 override 时，此描述改写为按 PD 页面模板还原，如“按 Product Design 策略详情页（模板 ID：pd-policy-detail）还原页面骨架（templateBase=product）”。", "components": [{"area": "标题栏", "iduxComponent": "页面模板指定标题栏组件", "source": "Common Design页面模板", "usage": "承载页面标题和导出、刷新等页面级操作"}, {"area": "筛选区", "iduxComponent": "IxProSearch", "source": "Common Design页面模板", "usage": "承载事件查询条件"}, {"area": "表格", "iduxComponent": "IxTable", "source": "Common Design页面模板", "usage": "承载事件列表字段和行内操作"}, {"area": "分页", "iduxComponent": "IxPagination", "source": "Common Design页面模板", "usage": "承载列表分页"}]},
      "wireframeNote": "线框图先继承概览表格页模板，再填入事件分析的业务内容；布局来源为已读取的Common Design页面模板。",
      "wireframe": {
        "templateId": "page-table-overview",
        "navigationType": "left-shaped",
        "layoutSource": "Common Design page-table-overview",
        "shell": {"globalNavigation": true, "titleBar": {"required": true, "type": "plain", "component": "页面模板指定标题栏组件"}, "contentContainer": {"required": true, "type": "page-content"}, "footer": {"required": false, "alignment": "", "height": "56px"}},
        "regions": [
          {"id": "global-nav", "templateRegion": "global-navigation", "position": "top", "required": true, "content": "全局导航"},
          {"id": "title-bar", "templateRegion": "title-bar", "position": "top", "required": true, "content": "页面标题行：事件分析 [导出] [刷新]"},
          {"id": "overview", "templateRegion": "overview", "position": "content-top", "required": true, "content": "概览统计区（数字统计型）：事件总数 42 | 待处置 12 | 高风险 5 | 已处置 25"},
          {"id": "filter", "templateRegion": "filter", "position": "content", "required": true, "content": "筛选工具栏：风险等级 时间范围 关键字 [查询]"},
          {"id": "table", "templateRegion": "table", "position": "content", "required": true, "content": "表格区：事件名称 | 风险等级 | 发现时间 | 操作"},
          {"id": "pagination", "templateRegion": "pagination", "position": "bottom", "required": true, "content": "分页区：上一页 1 2 3 下一页"}
        ],
        "variants": [],
        "ascii": "┌──────────────────────────────────────────────┐\n│ 事件分析                        [导出] [刷新] │\n├──────────────────────────────────────────────┤\n│ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ │\n│ │事件总数 │ │待处置  │ │高风险  │ │已处置  │ │\n│ │   42   │ │   12   │ │   5    │ │   25   │ │\n│ └────────┘ └────────┘ └────────┘ └────────┘ │\n│ [风险等级] [时间范围] [关键字]       [查询]  │\n│ ┌──────────────────────────────────────────┐ │\n│ │ 事件名称 | 风险等级 | 发现时间 | 操作     │ │\n│ │ 事件A    | 高       | 08-01    | 详情     │ │\n│ └──────────────────────────────────────────┘ │\n│ 上一页 1 2 3 下一页     共 42 条             │\n└──────────────────────────────────────────────┘"
      },
      "sections": [
        {"title": "概览统计区", "type": "概览区", "informationPurpose": "支持用户快速掌握事件总体风险态势", "decisionPoint": "是否需要立即查看高风险事件", "overviewStyle": "stat-number", "overviewMetrics": [{"name": "事件总数", "display": "数字", "iduxComponent": "IxCard", "description": "0值正常展示，不隐藏卡片"}, {"name": "待处置事件数", "display": "可点击数字", "iduxComponent": "IxCard", "description": "点击后表格筛选处置状态为待处置，统计卡片高亮反馈"}, {"name": "高风险事件数", "display": "可点击数字", "iduxComponent": "IxCard", "description": "点击后表格筛选风险等级为高"}], "description": "页面顶部横向卡片展示事件总数、待处置事件数、高风险事件数。高风险事件数为可点击数字，点击后下方表格筛选风险等级为高，统计卡片保持高亮反馈。", "actions": [{"name": "点击高风险事件数", "trigger": "直接生效", "feedback": "列表筛选风险等级为高", "source": "requirement"}], "interactionNotes": ["点击统计数字后刷新表格数据并同步筛选条件", "查询中表格展示loading"], "validationRules": ["无数据时统计数字展示0，不隐藏卡片"]},
        {"title": "事件表格区", "type": "表格区", "informationPurpose": "支持用户判断事件风险", "decisionPoint": "是否需要立即处置", "description": "位于概览统计区下方，承载事件查询、导出和单条事件操作。", "toolbar": ["导出按钮", "风险等级下拉多选", "时间范围选择器", "事件名称输入框"], "filterComponent": "IxProSearch", "filterComponentDescription": "使用一个高级搜索组件承载风险等级、发现时间和事件名称筛选；若改为平铺筛选，则在filterComponent中统一列出各独立iDux组件名称。", "filterFields": [{"name": "风险等级", "component": "下拉多选", "mode": "多选", "options": "高/中/低", "default": "全部", "description": "按风险等级筛选"}, {"name": "发现时间", "component": "日期范围", "mode": "范围", "options": "最近7天/最近30天/自定义", "default": "最近7天", "description": "按发现时间筛选"}, {"name": "事件名称", "component": "输入框", "mode": "模糊搜索", "options": "-", "default": "空", "description": "按事件名称搜索"}], "tableFields": [{"name": "事件名称", "display": "可点击文本", "iduxComponent": "IxButton link", "description": "点击打开事件详情抽屉；长文本单行省略并悬浮展示完整内容"}, {"name": "风险等级", "display": "单标签", "iduxComponent": "IxTag", "iduxComponentForm": "深色标签", "formCandidates": ["深色标签", "描边标签", "状态标签"], "formDecision": "标签无搜索/筛选语义，按 Common Design IxTag 判定小节选用深色标签（非可新增/可搜索形态）", "description": "高/中/低，使用红/橙/蓝标签；Common Design 中 IxTag 有多种标签形态，本页在 formCandidates 中登记候选、选用深色标签并在 formDecision 留痕判定结论"}, {"name": "发现时间", "display": "时间", "iduxComponent": "", "description": "普通文本展示，支持排序"}], "actions": [{"name": "查询", "trigger": "直接生效", "feedback": "按条件刷新表格结果", "source": "requirement"}, {"name": "重置", "trigger": "直接生效", "feedback": "清空条件并恢复默认列表", "source": "requirement"}, {"name": "处置", "trigger": "标准确认弹窗", "component": "IxModal.confirm", "text": "确认处置吗？处置后相关事件状态将变更，请谨慎操作。", "feedback": "处置成功后状态变为已处置", "source": "common-design", "sourceRef": "common-design/references/05-components/idux-component-map.md#modal"}], "interactionNotes": ["点击事件名称打开详情抽屉"], "validationRules": ["搜索无结果展示暂无符合条件的数据"]}
      ],
      "footerActions": {"visible": false, "containerType": "page", "alignment": "none", "actions": [], "source": "无底部操作"},
      "codingGuide": {
        "pageContext": {
          "pageId": "P001",
          "pageType": "标准列表页",
          "route": "/data-security/event-analysis",
          "codeAvailability": "verified",
          "visualBaselineRef": "src/pages/event-analysis/index.vue"
        },
        "implementationRules": [
          "优先复用已验证页面和业务组件",
          "严格使用页面字段表中指定的组件",
          "不得用原生 HTML 替代业务组件"
        ],
        "designReferences": [
          {"source": "product-design", "ref": "<product-design 文档路径>#<章节锚点>", "ability": "theme"},
          {"source": "common-design", "ref": "common-design/references/02-template/01-page-types.md#page-table-overview"},
          {"source": "code", "ref": "已验证代码: src/pages/event-analysis/index.vue"},
          {"source": "ai-fill", "ref": "AI 补齐: 自动补齐筛选项"}
        ],
        "pageItems": [
          {"id": "P01-C01", "scope": "page-shell", "name": "页面框架", "mode": "reuse-framework", "mappingRef": "M01", "mappingStatus": "verified", "target": {"path": "src/pages/event-analysis/index.vue", "export": "EventAnalysisPage"}, "sourceRefs": ["page:P01", "mapping:M01"], "dependencies": [], "requirements": ["复用事件分析页整体布局和固定字段", "新增概览统计区和事件表格区", "保留标题栏、筛选区、表格、分页结构"], "states": ["loading", "empty", "search-no-result", "error"], "mockContract": {"requiredFields": ["事件名称", "风险等级", "发现时间"], "updateAfterActions": ["查询后刷新列表"]}, "acceptanceCriteria": ["页面入口可访问", "页面结构与视觉参考页面一致", "筛选、分页和行内操作可用"], "prohibitedChanges": ["不得替换已验证的业务表格容器", "不得引入真实后端接口"]},
          {"id": "P01-C02", "scope": "toolbar", "name": "导出功能", "mode": "direct-reference", "mappingRef": "M02", "mappingStatus": "verified", "target": {"path": "src/components/export-btn/index.vue", "export": "ExportButton"}, "sourceRefs": ["page:P01", "section:toolbar"], "dependencies": ["P01-C01"], "requirements": ["复用已开发好的导出实现", "仅替换导出字段和文案"], "states": ["exporting", "export-success", "export-failed"], "mockContract": {"exportFields": ["事件名称", "风险等级", "发现时间"]}, "acceptanceCriteria": ["导出文件字段与列表一致", "导出中按钮展示loading"], "prohibitedChanges": ["不得新增真实导出接口"]},
          {"id": "P01-C03", "scope": "filter", "name": "筛选搜索组件", "mode": "component-reuse", "mappingRef": "M03", "mappingStatus": "verified", "target": {"path": "src/components/pro-search/index.vue", "export": "ProSearch"}, "sourceRefs": ["page:P01", "section:filter"], "dependencies": ["P01-C01"], "requirements": ["使用IxProSearch承载筛选", "补充风险等级、时间范围和事件名称筛选配置"], "states": ["expanded", "collapsed"], "mockContract": {"filterFields": ["风险等级", "发现时间", "事件名称"]}, "acceptanceCriteria": ["筛选条件可配置", "重置恢复默认列表"], "prohibitedChanges": ["不得替换为平铺筛选"]}
        ],
        "mockContract": {"requiredFields": ["事件名称", "风险等级", "发现时间"], "updateAfterActions": ["查询后刷新列表"]},
        "stateContract": {"loading": "查询中展示loading", "empty": "无数据显示空状态", "search-no-result": "搜索无结果展示暂无符合条件的数据"},
        "acceptanceCriteria": ["页面入口可访问", "视觉回归通过", "筛选、分页和行内操作可用"],
        "outOfScope": ["不实现真实后端接口", "不实现真实鉴权"]
      },
      "children": []
    }
  ],
  "codingGuide": {
    "overviewItems": [
      {"outputItem": "全局复用策略", "description": "说明优先复用哪些页面、组件和功能链路。"},
      {"outputItem": "全局Mock数据策略", "description": "说明整体Mock数据来源、结构和覆盖范围。"},
      {"outputItem": "全局编码边界", "description": "说明不实现真实后端、鉴权、复杂联调等。"},
      {"outputItem": "组件使用规则", "description": "严格按照页面区块、表格字段、表单字段中标注的组件名称开发，不得用原生HTML或其他组件替代；页面模板中已指定的标题栏、筛选区、表格、分页、弹窗、抽屉等组件，应按模板组件骨架实现；字段表中标注为标签、链接按钮、状态徽标、下拉选择、日期范围、开关等组件的内容，必须使用对应iDux或公司封装组件实现；未标注组件名称的普通文本/数字字段，可按常规文本渲染，如实现时发现交互含义，应回查Common Design组件映射表补齐。"},
      {"outputItem": "页面开发顺序", "description": "说明建议先开发哪些页面，后开发哪些页面。"}
    ],
    "overviewMockData": ["至少12条事件数据，覆盖高/中/低风险和待处置/处理中/已处置状态"],
    "overviewNotes": ["筛选基于Mock数据实时生效", "提交处置后更新当前行状态", "左侧目录用于切换页面内容，不要使用URL hash定位锚点开发目录。"],
    "overviewPrompt": "请基于本HTML说明书实现前端Demo，使用Mock数据并完成基础交互逻辑；总览页参考全局复用策略、Mock策略和编码边界，页面级交互与Coding要求参考各页面。"
  }
}
```

顶层 `designContext` 记录本次任务的设计依据装配结果，供 RULE-43 校验设计依据一致性，并由 RULE-80 校验 Theme 发现、来源解析和落位闭环：`commonDesign` / `productDesign` 记录命中的设计库与 `skillId`（`productDesign.matched` 表示是否匹配到 Product Design）；`themeResolution` 保存各 Design Skill 的完整主题目录、逐项扫描与有效主题，`themeContracts` 保存页面组合和下游锁定事项；`productDesign.coverage` 记录该产品对各层能力的关系（`relation`：inherit / extend / override）与适用页面（`appliesTo` 填 templateId，为空表示全部页面；旧 ID 在覆盖判定中自动归一为当前注册表 ID，`appliesTo` 声明后未命中本次任何页面由 RULE-56 以 TEMPLATE_COVERAGE_UNAPPLIED 告警）；`readLedger` 逐锚点记录实际读取状态（每条 `{ "ref": "<文档路径>#<章节/模板条目>", "status": "read|index-only" }`，整篇已读用 `#*`，命中要求文档与锚点同时一致）。页面 `templateContract.templateBase`（common / product）与 `productTemplateRef` 必须与覆盖判定一致：Product Design 声明页面模板 override 的页面必须 `templateBase=product` 且 `productTemplateRef` 非空；声明 extend / override 的任意能力（含模板）还须在适用页面的 `designReferences` 中登记 `source=product-design` 且 `ability` 对应的依据条目。页面 `templateId` 只允许“当前注册表标准模板 ID”或 `custom`：Product Design 在标准模板之外自定义页面模板时，用 `templateId=custom` + `baseTemplateId`（最接近的注册表标准模板 ID）+ `override.enabled=true` + `override.source/reason/affectedRules`，并同步 `templateBase=product` 与非空 `productTemplateRef`；禁止把 Product Design 自定义模板 ID 直接写入 `templateId`（RULE-04 阻断）或把其自定义页面类型名写入页面 `type`（RULE-06 阻断）；`templateSource` / `layoutSource` / 组件来源等模板引用文本一律写当前注册表 ID，出现已废弃旧 ID（如 `page-list-drawer`）由 RULE-56 以 LEGACY_TEMPLATE_ID_REF 告警。代码可用状态写入页面 `codingGuide.pageContext.codeAvailability`（兼容页面级 `codeAvailability` / `templateContract.codeAvailability`），缺省按 `unavailable` 处理。

PRD 点名的每个入口挂载点（包括宿主页面不在本次范围的入口，如"在安全事件页告警列表行内操作加入一条行为白名单规则"）必须写入顶层 `requirementEntryPoints`；范围外宿主另写入顶层 `entryHosts`。声明字段与校验规则见 references/01-workflow/04-demo-output-spec.md 第 11.17 节（RULE-52）。未声明 `requirementEntryPoints` 时 RULE-52 不启用。

需求延伸容器（由宿主页面按钮点击/表格字段点击/详情字段点击/行操作/导入/导出触发，且命中 Product Design 业务封装组件或代码识别已知业务封装功能）不在本说明书单独描述，改为在容器页面写入 `reuseBusinessComponent` 声明：`decision="reuse"`、`componentRef`（Product Design 组件锚点或代码证据）、`hostPageId`（宿主页面 ID，必须在本次范围内且确有打开该容器的 `operations` 入口）、`trigger`（取值为 按钮点击 / 表格字段点击 / 详情字段点击 / 行操作 / 导入 / 导出）、`basis`（`product-design` 或 `code`；`basis=code` 时另填 `codeEvidence`，形如 `src/xxx#Symbol`）。声明后该容器**不得**再产出 `wireframe.ascii`、`wireframe.regions`、区块字段（formFields/tableFields/detailFields/cardFields/filterFields）与 `footerActions`，只在宿主页面的内容区块或线框图中写一句"点击 X 打开 Y（复用 <组件名>，不单独绘制）"，容器保留一条 `scope=reuse-business-component`、`mode=reuse` 的开发项指向该业务组件；`basis=product-design` 时依据须锚点级登记到 `codingGuide.designReferences` 并在 `readLedger` 命中 `status=read`。需求直接点名的页面（主页面）不得使用该字段，必须完整产出。字段与校验规则见 references/01-workflow/04-demo-output-spec.md 第 11.24 节（RULE-59，声明后又自绘会以 REUSE_CONTAINER_OVER_DESCRIBED 阻断）。

### 4.1 多内容 Tab 页面示例

页面声明两个及以上内容 Tab 时，必须为每个 Tab 提供对应的 wireframe variant，并通过 tabId 关联；sections 绑定 tabId 便于 sections、tabs、variants、wireframe.regions 互相追踪。校验规则见 04-demo-output-spec.md 第 11.3 节。

```json
{
  "id": "P005",
  "name": "主机详情",
  "type": "详情抽屉",
  "containerType": "drawer",
  "detailSummaryFields": ["主机名称", "IP", "所属业务"],
  "tabs": [
    {"tabId": "tab-overview", "name": "概览"},
    {"tabId": "tab-source", "name": "来源与识别依据"},
    {"tabId": "tab-log", "name": "操作记录"}
  ],
  "operations": [
    {"id": "OP01", "action": "open-container", "label": "打开详情抽屉", "trigger": "表格行内操作",
     "targetPageId": "P005", "targetContainerType": "drawer", "confirm": false,
     "note": "从列表行内操作进入详情抽屉"}
  ],
  "wireframe": {
    "templateId": "detail-drawer",
    "variants": [
      {"tabId": "tab-overview", "preserveRegions": ["title-bar", "object-summary", "tab-bar", "drawer-footer"],
       "changedRegions": ["tab-content"], "ascii": "┌──────────────────────────────────────────────┐\n│ 标题栏：主机详情                       [关闭] │\n├──────────────────────────────────────────────┤\n│ ┌─ 单对象详情概览卡片 ─────────────────────┐ │\n│ │ [图标] 主机名称 主机A        [编辑][更多▼] │ │\n│ │        IP 10.0.0.1  所属业务 交易          │ │\n│ └─────────────────────────────────────────┘ │\n├──────────────────────────────────────────────┤\n│ Tab行：概览 | 来源 | 操作记录                │\n├──────────────────────────────────────────────┤\n│ 概览内容：操作系统 Linux                     │\n├──────────────────────────────────────────────┤\n│                                      [关闭]  │\n└──────────────────────────────────────────────┘"},
      {"tabId": "tab-source", "preserveRegions": ["title-bar", "object-summary", "tab-bar", "drawer-footer"],
       "changedRegions": ["tab-content"], "ascii": "┌──────────────────────────────────────────────┐\n│ 标题栏：主机详情                       [关闭] │\n├──────────────────────────────────────────────┤\n│ ┌─ 单对象详情概览卡片 ─────────────────────┐ │\n│ │ [图标] 主机名称 主机A        [编辑][更多▼] │ │\n│ │        IP 10.0.0.1  所属业务 交易          │ │\n│ └─────────────────────────────────────────┘ │\n├──────────────────────────────────────────────┤\n│ Tab行：概览 | 来源 | 操作记录                │\n├──────────────────────────────────────────────┤\n│ 来源内容：来源类型 自动识别；识别规则 资产指纹 │\n├──────────────────────────────────────────────┤\n│                                      [关闭]  │\n└──────────────────────────────────────────────┘"},
      {"tabId": "tab-log", "preserveRegions": ["title-bar", "object-summary", "tab-bar", "drawer-footer"],
       "changedRegions": ["tab-content"], "ascii": "┌──────────────────────────────────────────────┐\n│ 标题栏：主机详情                       [关闭] │\n├──────────────────────────────────────────────┤\n│ ┌─ 单对象详情概览卡片 ─────────────────────┐ │\n│ │ [图标] 主机名称 主机A        [编辑][更多▼] │ │\n│ │        IP 10.0.0.1  所属业务 交易          │ │\n│ └─────────────────────────────────────────┘ │\n├──────────────────────────────────────────────┤\n│ Tab行：概览 | 来源 | 操作记录                │\n├──────────────────────────────────────────────┤\n│ 操作记录：08-01 | admin | 更新配置            │\n├──────────────────────────────────────────────┤\n│                                      [关闭]  │\n└──────────────────────────────────────────────┘"}
    ]
  },
  "sections": [
    {"id": "object-summary", "title": "对象摘要", "type": "object-summary",
     "detailSummaryCard": {
       "component": "IxCard",
       "sourceRef": "common-design/references/02-template/01-page-types.md#21-单对象详情概览卡片",
       "icon": {"field": "主机类型图标"},
       "title": {"field": "主机名称"},
       "supportingFields": ["IP", "所属业务"],
       "actionPlacement": "right"
     },
     "cardFields": [{"name": "主机名称"}, {"name": "IP"}, {"name": "所属业务"}],
     "actions": [
       {"name": "编辑", "trigger": "链接文本按钮", "component": "IxButton", "feedback": "打开编辑容器", "source": "requirement"},
       {"name": "更多", "trigger": "链接文本按钮", "component": "IxDropdown", "feedback": "展开其余对象操作", "source": "common-design", "sourceRef": "common-design/references/02-template/01-page-types.md#21-单对象详情概览卡片"}
     ]},
    {"title": "概览", "type": "overview", "tabId": "tab-overview", "fields": ["操作系统", "运行状态"]},
    {"title": "来源与识别依据", "type": "descriptions", "tabId": "tab-source", "fields": ["来源类型", "识别规则"]},
    {"title": "操作记录", "type": "timeline", "tabId": "tab-log", "fields": ["操作人", "操作时间", "操作内容"]}
  ]
}
```

要点：
- `tabs` 中 `tabId` 唯一；`variants` 数量与 `tabs` 一致，每个 variant 通过 `tabId` 关联对应 Tab，不允许孤立 variant。
- 每个 variant 的 `preserveRegions` 必须保留公共页面外壳（标题栏、对象摘要、Tab 行、底部操作区），`changedRegions` 声明当前 Tab 内容区，`ascii` 绘制完整内容区线框图。
- 单内容 Tab 或普通详情页不要求 variants，仍可使用单张 wireframe。

### 4.2.1 共用线框差异声明（RULE-62，可选）

同个对象的新增、编辑、查看共用同一布局且 UI 完全一样（同模板 ID、同页面类型、仅数据与标题不同）时，只绘制一份线框：主页面（如新增）完整绘制 `wireframe.ascii`；从页面（如编辑）**不写 `wireframe`**，改为在页面顶层声明两个字段：

- `wireframeSharedWith`：主页面页面 ID（主页面必须存在于 `pages` 且已完整绘制线框，模板 ID 与页面类型须与本页一致；主页面不得再声明共用，禁止链式共享）；
- `wireframeDiff`：一句话差异说明（标题变化、数据来源、回填字段等，如"标题改为「编辑主机资产」，表单回填既有数据"），缺失或为空告警。

声明后从页面跳过骨架区域、区域顺序、绘制质量、footer 对齐、表格按钮位置、表单布局等全部线框结构类校验；对象不一样（UI 不同）不得共用，仍须各自完整绘制。校验规则见 references/01-workflow/04-demo-output-spec.md 第 11.27 节。

```json
{"id": "P003", "name": "编辑主机资产", "type": "表单弹窗",
 "wireframeSharedWith": "P002", "wireframeDiff": "标题改为「编辑主机资产」，表单回填既有数据"}
```

### 4.2.2 已有页面增量修改声明（RULE-74，条件式）

当本次需求是在真实已有页面、弹窗或抽屉上做局部修改时，页面顶层声明以下字段；新建页面不声明，不受该规则影响：

```json
{
  "id": "P006",
  "name": "编辑策略",
  "changeMode": "modify-existing",
  "deliveryMode": "modify-existing",
  "existingPageIdentity": {
    "targetPageId": "P006",
    "evidence": {
      "navPath": ["策略管理", "策略列表", "编辑策略"],
      "route": "/policy/list",
      "title": "编辑策略",
      "codeRefs": ["src/pages/policy/index.vue#PolicyEditor"],
      "matchedBy": ["route", "title", "component"],
      "identitySource": "code"
    }
  },
  "changeScope": {
    "preserve": ["页面标题栏", "原有筛选与列表区", "原有保存按钮"],
    "add": ["风险处置配置区"],
    "modify": ["基础配置区"],
    "remove": [],
    "placementNotes": ["风险处置配置区位于基础配置区之后、原有保存按钮之前"]
  },
  "wireframe": {
    "ascii": "┌ 已有策略编辑页 ───────────────────┐\n│ 页面标题栏【保留原有页面内容，不修改】│\n├───────────────────────────────────┤\n│ 【本次修改：基础配置区】            │\n│ 策略名称  [____________]           │\n│ 生效范围  [全部终端 ▼]             │\n├───────────────────────────────────┤\n│ 【本次新增：风险处置配置区】        │\n│ 处置方式  [自动隔离 ▼]             │\n├───────────────────────────────────┤\n│ 原有列表区【保留原有页面内容，不修改】│\n│                           [保存]   │\n└───────────────────────────────────┘"
  },
  "codingGuide": {
    "implementationRules": [
      "本页为已有页面增量修改，只实现本次新增/修改项；未列入变更范围的结构、字段、交互、样式和数据逻辑保持原样。"
    ],
    "acceptanceCriteria": [
      "保留区域无非需求改动",
      "风险处置配置区位于基础配置区之后、原有保存按钮之前",
      "基础配置区与线框整块一致",
      "原有保存操作继续可用"
    ]
  }
}
```

约束：`preserve` 必须非空，`add` / `modify` / `remove` 至少一项非空；有新增内容时 `placementNotes` 必须非空。`add` 与 `modify` 中的名称须在线框对应标记中出现。未变区域可分成多个占位行，以位置关系表达新增内容插在何处；不能把所有未变内容合并成一个脱离实际位置的笼统占位。修改已有区块内任一内容时，该区块必须整块重绘，不能只画一个孤立字段。弹窗/抽屉/页面原有的关闭、确定、取消、保存等容器级关键操作即使未修改也必须保留在线框中。

若只增加数据或状态呈现，不改变 UI 结构，使用专门的 data-only 分支：

```json
{
  "id": "P002",
  "name": "操作日志",
  "changeMode": "modify-existing",
  "deliveryMode": "data-only",
  "existingPageIdentity": {
    "targetPageId": "P002",
    "evidence": {
      "navPath": ["系统管理", "操作日志"],
      "route": "/system/operation-log",
      "title": "操作日志",
      "codeRefs": ["src/pages/system/operation-log/index.vue#OperationLog"],
      "matchedBy": ["route", "title", "component"],
      "identitySource": "code"
    }
  },
  "changeScope": {
    "preserve": ["操作日志页面容器", "筛选区", "表格结构", "分页"],
    "add": [],
    "modify": [],
    "remove": [],
    "dataVariants": ["新增执行中状态日志数据"],
    "placementNotes": ["继续使用原操作日志表格与状态列，位置及 UI 结构不变"]
  },
  "wireframe": {
    "ascii": "┌ 操作日志页面 ──────────────────┐\n│ 原页面容器、筛选、表格、分页       │\n│ 【保留原有页面内容，不修改】       │\n│ 【数据/状态变体：新增执行中状态日志数据】│\n└────────────────────────────────┘"
  },
  "codingGuide": {
    "implementationRules": [
      "本页为已有页面数据/状态变体，只更新 Mock 数据、状态枚举、数据映射或已有组件条件分支；UI/结构/布局保持不变。"
    ]
  }
}
```

data-only 时 `dataVariants`、`preserve`、`placementNotes` 必填，`add/modify/remove` 必须为空；开发项不得出现新建页面、路由、菜单、页面容器、工具栏、筛选、表格、表单、抽屉、弹窗或视觉区块。

### 4.3 需求入口落位声明（RULE-52）

PRD 中用户明确要求新增的每个入口挂载点（含宿主页面不在本次范围的情况）都要在顶层 `requirementEntryPoints` 逐条声明；范围外宿主在顶层 `entryHosts` 登记。只要识别到 PRD 点名入口，此声明即为必填；未声明时 RULE-52 不启用。入口清单与 out-of-scope 宿主落位说明由 HTML 生成器渲染进设计说明书（"需求入口清单"区块），编码阶段直接可查。

字段定义：

- `requirementEntryPoints[]`：每个元素 `{ id, host, hostScope, location, trigger, container, source, hostEvidence }`
  - `host`：入口宿主页面标识（in-scope 填 `pages` 中的页面 id 或页面名称；out-of-scope 填宿主页面名称，需与 `entryHosts` 对应项一致）
  - `hostScope`：`in-scope`（宿主页面是本次要做的页面）或 `out-of-scope`（宿主页面在本次范围外，仅借宿主加入口）
  - `location`：宿主页面内的落位位置（区块 / 列 / 模块，如"告警列表操作列"）
  - `trigger`：触发元素（按钮 / 行内操作 / 工具栏 / 图标，如"加入行为白名单"）
  - `container`：点击后打开容器的页面 id 或名称（须与打开的弹窗/抽屉设计对象一致）
  - `source`：PRD 锚点（如"PRD F1"）
  - `hostEvidence`：宿主页面身份证据（见 4.4；`out-of-scope` 宿主必填，`in-scope` 宿主可选）
- `entryHosts[]`：范围外宿主登记，每个元素 `{ id, name, scope, read, readTier, wireframe, devItem }`
  - `id` / `name`：与 `requirementEntryPoints[].host` 对应
  - `scope`：固定 `out-of-scope`
  - `read` / `readTier`：宿主页面是否已完成 Tier1 精读（`read: true` 或 `readTier: "tier1"`）
  - `wireframe`：宿主落位说明（一行文字即可，**不要求绘制宿主完整线框图**）：宿主内位置 + 触发元素 + 打开容器 + 编码要求；缺失或未含位置/触发元素告警（RULE-52 `ENTRY_NOT_DRAWN`）
  - `devItem`：该入口对应的开发项 ID（挂在打开容器的页面的 `codingGuide.pageItems` 下，`scope` 建议 `entry-point`）
- `pageIdentityRefs[]`（可选）：复用 / 相似页面定位声明，每个元素 `{ id, name, evidence }`，`evidence` 结构同 4.4；声明后逐项校验（RULE-53）。

```json
{
  "requirementEntryPoints": [
    {"id": "EP01", "host": "P002", "hostScope": "in-scope", "location": "策略列表工具栏",
     "trigger": "加入白名单", "container": "P003", "source": "PRD F1"},
    {"id": "EP02", "host": "安全事件页", "hostScope": "out-of-scope", "location": "告警列表操作列",
     "trigger": "加入行为白名单", "container": "P003", "source": "PRD F1",
     "hostEvidence": {
       "navPath": ["安全事件", "事件详情", "告警列表"],
       "prdNavPath": ["安全事件", "事件详情", "告警列表"],
       "route": "/security/events/:id?tab=alarm-list",
       "title": "告警列表",
       "tabs": ["事件详情", "告警列表", "告警链"],
       "codeRefs": ["src/pages/security/alarm-list/index.tsx"],
       "matchedBy": ["route", "tab", "title"],
       "candidates": ["alarm-list", "alert-list"],
       "rejected": [{"candidate": "alert-list", "reason": "该页面为告警链，非告警列表"}]
     }}
  ],
  "entryHosts": [
    {"id": "安全事件页", "name": "安全事件页/告警列表", "scope": "out-of-scope",
     "read": true, "readTier": "tier1",
     "wireframe": "宿主：安全事件页/告警列表（范围外，不重绘线框）；位置：告警列表操作列；触发：加入行为白名单（新增入口按钮）；打开：行为白名单表单抽屉 P003；编码要求：操作列追加按钮并绑定 P003-E01",
     "devItem": "P003-E01"}
  ]
}
```

落位要求：in-scope 入口必须在宿主页面 `sections` 的 `actions` 或页面 `operations`（`open-container`/`targetPageId`）中体现该触发元素与打开容器，并在宿主线框图中绘制入口；out-of-scope 入口必须完成 Tier1 精读、绘制宿主页面结构与入口、并建立对应开发项。详见 references/01-workflow/04-demo-output-spec.md 第 11.17 节。

### 4.4 页面身份证据 hostEvidence（RULE-53）

定位到任何“既有页面”（入口宿主、复用页面、相似页面）时，必须给出可核验的身份证据，证明定位到的就是 PRD 点名的那个页面；**禁止以文件名 / 目录名作为定位依据**。声明 `requirementEntryPoints`（`out-of-scope` 宿主）或 `pageIdentityRefs` 时 RULE-53 启用。

字段定义（`hostEvidence`）：

- `navPath[]`：逐级导航路径，如 `["安全事件","事件详情","告警列表"]`
- `prdNavPath[]`（可选）：PRD 原文声明的路径，用于与 `navPath` 对证末级语义
- `route` / `menu` / `menuPath`：路由或菜单配置中的稳定标识（代码模式必填其一）
- `title`：页面标题或组件导出名
- `tabs[]`（可选）：所属页面的 Tab 集合
- `codeRefs[]`：实际打开对证并命中的代码实体路径（代码模式必填）
- `matchedBy[]`：命中依据，须含 `route`/`menu`/`tab`/`title`/`component` 等强锚点；出现 `filename`/`dir`/`path` 等文件名类即阻断
- `candidates[]` / `rejected[]`（可选）：形近 / 近义候选与逐条排除理由
- `identitySource`（可选）：`code`（默认，环境有完整代码）或 `degraded`（无代码 / 不完整，退化为以 `title` + `tabs`/`navPath` 对证）

校验（RULE-53）：

- `HOST_IDENTITY_UNVERIFIED`（error）：缺证据或证据不全（`navPath` 空；代码模式缺 `route`/`codeRefs`；退化模式缺 `title` 与 `tabs`）
- `HOST_IDENTITY_FILENAME_ONLY`（error）：`matchedBy` 含文件名 / 目录名，或不含任何强锚点
- `HOST_IDENTITY_AMBIGUOUS`（warning）：存在多个形近候选但未记录排除理由
- `HOST_NAVPATH_MISMATCH`（error）：代码导航路径末级与 PRD 声明路径末级对不上（疑似张冠李戴，如 `alert-list`/告警链 误判为 `alarm-list`/告警列表）

命名歧义陷阱（须逐级对证，不得近似匹配）：`alert-list`（告警链）≠ `alarm-list`（告警列表）、事件 vs 告警、策略 vs 规则 等。详见 references/01-workflow/03-demo-page-decomposition.md 4.6.6 与 04-demo-output-spec.md 11.18。

## 5. Coding计划执行模板

### 5.1 HTML生成后的询问

```text
HTML设计说明书已生成。请先查看HTML页面内容；如果HTML中有需要调整的页面结构、字段、交互、状态或说明内容，可以直接告知修改点，我会先更新并重新生成最新HTML。HTML 说明书是需用户确认的设计产物，确认后我会自动执行代码映射并输出 Coding Plan，随后直接开始 Coding，不再等待额外确认。
```

### 5.2 Coding计划输出

```text
- 总览AI Coding指导：<写全局复用策略、全局Mock数据要求、全局编码边界、全局一致性要求和页面开发顺序>。
- 页面级AI Coding指导：<按每个页面列出编号、开发对象、开发方式、复用与代码映射、实现要求、完成判定；例如页面框架、导入/导出、资产选择器、筛选组件、表单、弹窗、抽屉等>。
- 参考已有页面开发：<列出会参考的已开发页面、代码模块或目录；无则写“暂无”>。
- 开发顺序：<按页面层级列出先后顺序，先父级主页面，再新增、编辑、详情、弹窗或抽屉等子页面>。

如 HTML 说明书无需调整，我将按以上 Coding Plan 自动开始编码。
```
```
