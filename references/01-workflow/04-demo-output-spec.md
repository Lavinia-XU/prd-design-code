# Demo输出规格

## 目录

1. [HTML逐页设计说明](#8-html逐页设计说明)
2. [HTML说明书结构](#9-html说明书结构)
3. [自检规则](#10-自检规则)
4. [设计闭环自动校验](#11-设计闭环自动校验)

## 8. HTML逐页设计说明

### 8.1 逐页内容描述

每个页面按以下结构写入HTML说明书。HTML视觉层级必须明确：页面标题使用24号；页面目标、页面基础信息、页面内容区块、底部操作、页面级AI Coding指导等一级小标题使用18号；页面内容区块名称使用16号；字段、按钮/可点击操作、展示形式与取值范围、交互反馈、校验边界等三级小标题使用14号；正文、列表、表格内容使用12号。

```markdown
## 页面ID-页面名称

## 页面类型

<填写页面类型中文名与页面模板 ID，格式为"中文名（模板 ID：xxx）"，如"基础表格页（模板 ID：page-table-basic）"、"表单抽屉（模板 ID：form-drawer）"；页面模板被 Product Design 声明 override 时，直接展示 Product Design 定义的页面模板中文名与模板 ID（PD override 模板视为注册表新增模板，不再保留 Common Design 底层 ID），并补注"templateBase=product"与模板出处锚点；自定义页面类型写"自定义页面类型（templateId=custom，基础模板 ID：<注册表标准模板 ID>）"。模板 ID 取自当前模板注册表 references/02-template-contracts/common-design-template-registry.json 与 Design Context 中已声明的 PD override 模板，必须与 templateContract.templateId 完全一致，禁止写历史旧模板 ID（RULE-56 以 LEGACY_TEMPLATE_ID_REF 告警）>

## 页面内容区块

先整体说明页面内不同内容区块之间的位置关系，并遵守该页面类型已定义好的方位位置，不要自行组合新的上下左右关系，避免把页面结构弄混。若页面内有明显白色卡片承载内容，按卡片划分；若没有明显卡片，按业务内容模块划分。若页面有多个内容区块，按先上后下、先左后右逐个描述区块，让读者通过区块描述即可看出页面设计结构关系。

若页面为已有页面增量修改，页面对象必须声明 `changeMode: "modify-existing"`、`existingPageIdentity`（或引用）与 `changeScope`，并在页面内容区块开头先展示“既有页面身份”和“已有页面增量修改”边界：本次保留、新增、修改、删除及新增内容位置关系。固定约束文案为“本页为已有页面增量修改，只实现本次新增/修改项；未列入变更范围的结构、字段、交互、样式和数据逻辑保持原样。”页面内容区块只详细描述本次新增/修改/删除内容；未变区不重复展开字段与交互细节，以 `changeScope.preserve` 和线框占位承载。若 `deliveryMode=data-only`，改为展示数据/状态变体，明确 UI/结构/布局保持不变，`changeScope.add/modify/remove` 为空。

实际输出时应根据页面结构完整列出所有区块，不限于表格区和表单区；常见区块还包括概览区、详情信息区、图表区、操作区、步骤条、提示说明区等。区块划分要确保业务完整性，不要为了套格式把同一个业务对象的工具栏、筛选和列表拆散。**例外（复用业务组件容器）**：拆解出来的容器若命中 Product Design 业务封装组件（或代码识别已知业务封装）且属于需求延伸容器，则**不在本说明书单独描述该页面**——不写页面内容区块、不画线框图、不写底部操作，只在宿主页面的内容区块/线框图中写一句"点击 X 打开 Y（复用 <组件名>，不单独绘制）"，并把该组件登记为开发项与设计依据；自绘样式会与业务实现不一致、误导编码（详见 11.24 RULE-59，声明复用后又自绘会被 REUSE_CONTAINER_OVER_DESCRIBED 阻断）。以下仅为区块描述格式示例，不代表页面只能包含这些区块。生成HTML的JSON中，表格字段必须使用`tableFields`数组，表单字段必须使用`formFields`数组，脚本会将二者渲染为HTML表格；不要把表格字段或表单字段只写成普通`fields`文本列表。字段内容必须写在对应形态渲染的键上（表单字段用`rules`/`tips`，筛选项用`options`/`description`，表格字段用`display`/`description`，键对照见本文件“字段形态键对照（RULE-41）”小节），跨形态套键会导致HTML对应列静默空白并被RULE-41阻断。需求或规范中明确列出的字段（表格列、表单项、筛选项、详情描述字段、配置项等）必须全部被设计承载：逐项落入对应区块的字段数组，或经设计手法合并承载时在页面 `mergedFields` 登记合并声明（覆盖是**包含关系**而非一一对应——需求配置项不一定一一映射为界面配置项，如国家/地区/省份/城市可合并为"地理位置"级联配置、周期类型/每周几/时间可合并为"执行周期"复合配置，合并须逐字段显式声明去向，禁止静默过滤或仅简述，详见 11.37）；页面对象写入`requirementFieldNames`（需求/规范明确要求的字段名数组）、`excludedFields`（字段名到排除原因的映射）与`mergedFields`（字段名到合并声明的映射），校验器以 RULE-36 检查需求字段是否全部承载，缺失字段阻断生成。带固定选项的下拉类字段（表单下拉、筛选下拉及单选/多选等枚举控件）必须把选项逐项完整列出，禁止用“等/例如/…”只举例；页面对象写入`requirementOptionSets`（字段名到完整选项列表的声明），校验器以 RULE-48 检查声明选项是否全部落入表单`rules`或筛选`options`单元格（缺失阻断），并对未声明选项集的选择类字段做截断指纹告警（详见本文件 11.13）。需求源枚举表含分组/层级列时（`requirementOptionSets[].dimension=group/hierarchy`，或 `sourceColumns` 声明 ≥2 列自动视为分组）必须在选项单元格保留该维度（“组名：选项A/选项B”或“父级 → 子级”），压平为单层列表会被 RULE-48 以 OPTION_DIMENSION_LOST 告警；承载该维度的控件形态不在此判定，按 RULE-54 依 Common Design widget patterns（`03-patterns/03-widget-patterns/`）判定并锚点级登记依据。

页面内容区块的信息设计完成后，再执行视觉增强分流。无需用户预先给出视觉手法：AI 根据区块中的指标、状态、趋势、阶段、进度、证据、关系、前后变化和用户判断目标推导表达方式。需要增强时，页面对象用 `visualDesign.targets` 按 `sectionId` 指向具体区块；整页增强使用 `sectionId: "page"`；区块也可直接写同结构 `visualDesign`。HTML 预览中，整页视觉方案展示在“页面内容区块”开头，局部视觉方案紧跟对应区块，不单独增加与内容脱节的页面级视觉卡片。未命中增强的区块继续按标准模式展示；例如概览表格页可只增强概览区，下方表格保持标准结构。

每个 `mode=enhanced` 的目标至少包含：`reason`（为什么增强）、`informationTraits`（信息特征）、`visualIntent`（视觉目标）、`selectedExpression`（AI 选择的表达方式）、`dataMapping`（真实数据到表达方式及业务目的的映射）；可补充 `visualTone` 与 `implementationConstraints`。视觉表达可以使用指标卡、状态摘要、步骤链、时间线、进度表达、证据卡、结果卡或前后对比，也允许 AI 根据业务内容选择其他合理方式，但不得为了装饰新增无数据来源的图表、状态和业务内容。视觉增强不得改变页面容器、模板骨架、字段语义、状态、操作、权限、校验和已有页面 `changeScope.preserve`。

视觉表达的来源必须继续遵守设计依据登记规则：AI 根据本页信息设计自主选择的表达方式，在 `codingGuide.designReferences` 登记 `source: "ai-fill"`，`ref` 写可识别的视觉推导说明；直接继承 Product Design / Common Design 的表达或组件规则时，登记对应来源和精确文档锚点，不得把 AI 选择伪装成设计库硬规则。

### Wireframe / ASCII 线框图

每个页面在页面内容区块之后，必须补充`Wireframe / ASCII 线框图`，用于表达页面整体结构、主要区块、展示元素和操作区域。线框图不是视觉稿，不要求像素级精确，但必须让AI Coding能看懂页面容器关系、布局层级、关键字段、状态信息和按钮位置。若页面存在多个内容切换Tab，必须按每个Tab分别绘制对应内容区块的线框图，不要只画一个总图；如果页面同时存在步骤条等内容切换控件，也按同样方式处理，按每个步骤分别绘制对应内容区块的线框图。若是标题栏里的分层Tabs页标题，Tab仍然必须和标题同一行展示，不能下沉到内容区。

生成HTML的JSON中，wireframe必须使用结构化对象作为唯一可信来源，不能只写自由文本；纯字符串wireframe仅作为legacy输入，进入兼容模式警告，strict模式下禁止生成HTML。结构化wireframe至少包含：

- `templateId`、`navigationType`、`layoutSource`：绑定标准页面模板与导航类型；
- `shell`：`globalNavigation`、`titleBar`（required/type/component）、`contentContainer`、`footer`（required/alignment/height）等页面外壳属性；
- `regions`：区域数组，每项包含`id`、`templateRegion`（对应模板必需区域）、`position`、`required`、`component`、`content`；
- `variants`：多步骤或Tab页面必须输出主结构图和每个步骤/Tab一张完整变体图，每张变体包含`preserveRegions`（保留公共外壳区域）与`changedRegions`（变化区域）及`ascii`。

已有页面增量修改时，结构化线框额外遵守：完整保留 `shell`、模板 `regions` 顺序和容器级关键操作；未改区域在其原位置用 `【保留原有页面内容，不修改】` 占位并保留区域名称，不展开内部细节；`changeScope.add` 每项须完整绘制并标 `【本次新增：<名称>】`；`changeScope.modify` 每项须将受影响区块整块重绘并标 `【本次修改：<区块名>】`；新增内容的相对位置须同时能从 ASCII 上下关系和 `changeScope.placementNotes` 看出。data-only 页面不绘制新的 UI 结构，在原区块位置标 `【数据/状态变体：<dataVariants 项>】`。该口径仍属于“完整容器布局”，不等于完整重画存量页面细节。

每个页面必须同时填写`templateContract`（templateId/baseTemplateId/templateBase/productTemplateRef/navigationType/templateSource/requiredRegions/optionalRegions/regionOrder/footerContract/componentContract/wireframeContract/override），与结构化wireframe形成闭环；`componentContract` 除按区域声明骨架/字段组件外，须用 `patternComponents` 承载 Pattern 层（如筛选方式 Pattern）算出的组件结论，每项含 `when` / `components` / `source` / `ability`，并同步登记 `codingGuide.designReferences` 的对应 ability 依据，不得使 Pattern 结论遗留在 Pattern 层；`templateBase`取值`common`（默认，模板结构与线框样式继承 Common Design 页面模板）或`product`（匹配 Product Design 声明该页模板 override，模板结构与线框样式以 Product Design 页面模板为准）；`templateBase=product` 时必须填写`productTemplateRef`，指向 Product Design 页面模板文档原文锚点（格式`<文档路径>#<章节/模板条目>`）；模板结构、覆盖范围、必需区域、区域顺序与 footer 契约结论必须基于模板文档原文精读得出并登记到`codingGuide.designReferences`，禁止仅凭索引、摘要或他方转述下结构结论；页面type、templateId、layout、sections、wireframe、footerActions、componentContract和codingGuide必须一致，禁止出现模板结构与线框结构冲突。模板注册表见references/02-template-contracts/common-design-template-registry.json，生成HTML前由scripts/validate_demo_spec.py自动校验，校验失败阻断HTML生成。页面模板 ID 取值口径（强制）：`templateId` 只允许两种写法——①当前模板注册表中的标准模板 ID（无论最终以 Common Design 还是 Product Design 为准，底层结构均取该标准模板，Product Design 覆盖用`templateBase=product`+非空`productTemplateRef`表达）；②`custom`（Product Design 在标准模板之外自定义了页面模板时：`templateId="custom"`+`baseTemplateId`填最接近的当前注册表标准模板 ID+`override.enabled=true`+`override.source`写明 Product Design 模板出处+`override.reason`+`override.affectedRules`，并同步填写`templateBase=product`与非空`productTemplateRef`）。禁止把 Product Design 自定义模板 ID 直接写入`templateId`（RULE-04 以 TEMPLATE_NOT_REGISTERED 阻断），禁止把 Product Design 自定义页面类型名写入页面`type`（RULE-06 以 UNREGISTERED_TYPE 阻断）；页面类型中文名一律以当前模板注册表`name`为准（历史名"步骤条配置页""仪表盘页"已分别改为"下钻步骤条配置页"与"Dashboard"，旧名废弃）。历史旧模板 ID（`page-list-modal`/`page-list-drawer`/`page-detail-drawer`/`page-detail-log`/`page-form-modal`/`page-form-drawer`）仅作兼容识别（RULE-43 覆盖判定自动归一为当前 ID），不得作为新产出；出现在`templateSource`/`layoutSource`/组件来源等模板引用文本中会被 RULE-56 以 LEGACY_TEMPLATE_ID_REF 告警。

HTML说明书中的线框图部分只展示对确认页面结构有用的内容：先展示完整ASCII线框图，线框图下方再补充线框说明（wireframeNote）、线框图结构依据和线框变体；线框变体必须包含对应步骤/Tab的`ascii`线框图才展示，缺少线框图的变体不输出。模板契约（templateId、navigationType、templateSource、模板必需区域、区域顺序、底部操作契约）不属于面向用户的线框图展示内容，移入页面级AI Coding指导作为AI Coding的结构化输入；`regions`数组仅用于模板契约校验与区域一致性检查，不渲染为表格展示；区域对应的组件和内容由页面内容区块（sections）承载。

线框图布局必须参考已读取的Common Design页面模板，以及用户资料、Product Design或已有代码中明确的页面类型结构；仅当已读取规则没有覆盖时，才根据页面目标选择常见B端页面骨架，再补充标题栏、表格工具栏等通用部件，最后填入当前业务元素。底部操作区的位置、按钮顺序和布局必须继承当前页面类型或容器形态对应的Common Design模板；除非PRD、用户确认或匹配Product Design明确覆盖，不得将同一操作区按钮拆分为左右两侧，也不得混用不同容器的布局规则。按钮顺序、必需区域、区域顺序、容器形态等具体设计规则一律以已读取的 Common Design 页面模板及模板注册表为准（见 references/02-template-contracts/common-design-template-registry.json），本 Skill 不保存按钮顺序与模板结构细节。

线框图必须包含：

- 顶部标题栏：页面标题、状态徽标、页面级快捷操作；标题栏必须根据页面进入方式和页面层级选择基础标题栏、下钻页标题栏或分层 Tabs 页标题。
- 中间内容区：筛选区、工具栏、表单分区、表格字段、状态展示、描述列表、概览卡片、提示说明、主要按钮。
- 底部按钮区：保存、取消、提交、下一步、关闭等页面级操作；若为页面级sticky操作栏，需要与内容区分离。
- 必要的层级说明：尤其是Tab、卡片、弹窗、抽屉、下钻页、底部固定栏等容易混淆的容器关系。
- 已有页面增量修改边界：页面/弹窗/抽屉的真实容器骨架与保存、确定、取消、关闭等关键操作；未变区占位；新增区和修改区标记；新增内容相对原内容的位置。若修改已有区块内的部分内容，该区块必须整体重绘。

生成HTML的JSON中，页面级线框图写入页面对象的`wireframe`字段；如需解释容器关系，写入`wireframeNote`字段。脚本会将其渲染为HTML里的“Wireframe / ASCII 线框图”卡片。

#### 示例：Tab配置表单页线框图

层级说明：该示例按配置表单页结构绘制，标题栏采用分层Tabs页标题；页面标题、纵向分割线和Tab在同一行展示；Tab下方内容区为独立容器，内容区不嵌套在Tab容器内；表单配置内容区与底部按钮区属于同一个配置表单页主容器，底部按钮区高度约56px且按钮左对齐，默认按钮示例为[保存]。

```text
┌──────────┬──────────────────────────────────────────────────────────────┐
│          │ 分层 Tabs 页标题（同一行，紧贴左侧导航）                      │
│          │ LDAP 企业身份 │ 连接配置   组织树   人员导入                  │
│  左侧    ├──────────────────────────────────────────────────────────────┤
│  深色    │ ↓ 间距 8px                                                   │
│  导航    │ ┌────────────────────────────────────────────────────────┐  │
│          │ │ 表单配置内容区                                         │  │
│          │ │ (左右 20px + 卡片 12px = 视觉总间距 32px)              │  │
│          │ │                                                        │  │
│          │ │ 分区标题# 服务器配置                                   │  │
│          │ │ 配置名称      [________________________](带字数计数)   │  │
│          │ │ 服务器地址    [________________________ *]             │  │
│          │ │ 端口            [____]                             │  │
│          │ │ 连接协议        LDAPv3● LDAPv2○ LDAPSv3○             │  │
│          │ │ 企业目录根范围 [________________________________ *]    │  │
│          │ │ 用户查询范围   [________________________________ *]    │  │
│          │ │ OU 查询范围    [________________________________ *]    │  │
│          │ │ 连接账号      [________________________ *]             │  │
│          │ │ 连接凭证      [•••••••••] [重置]                       │  │
│          │ │               [测试连接]                               │  │
│          │ │                                                        │  │
│          │ │ ↓ 间距 8px                                             │  │
│          │ │ 分区标题# 同步设置                                     │  │
│          │ │ 自动全量同步周期 [ 6 ] 小时                            │  │
│          │ │ 启用/禁用        [开关]                                │  │
│          │ │ 最近一次同步     ●成功 2026-08-05 14:32:00 [查看原因]  │  │
│          │ │ 手动同步         [手动同步]（同步中显示进度）           │  │
│          │ │                                                        │  │
│          │ │ 说明：平台仅支持一个外部身份源 / LDAP只读不回写         │  │
│          │ ├────────────────────────────────────────────────────────┤  │
│          │ │ 底部按钮区 (56px，按钮左对齐)                          │  │
│          │ │ [保存]                                                 │  │
│          │ └────────────────────────────────────────────────────────┘  │
│          │         ← 12px →                              ← 12px →     │
└──────────┴──────────────────────────────────────────────────────────────┘
```

表单独列口径（强制，RULE-57）：表单配置项必须**每行一个配置项**，label 在左、控件在右、水平同一行；禁止把两个配置项画在同一行（如上例"端口"与"连接协议"必须分两行）。表单布局真值以已读取的 Common Design 表单规范为准，须锚点级登记到 `codingGuide.designReferences` 并在 `readLedger` 命中 `status=read`；线框出现一行多配置项给 `FORM_LAYOUT_MULTI_COLUMN`（warning），label 与控件不在同一行给 `FORM_LAYOUT_LABEL_NOT_INLINE`（warning），表单布局依据未登记或未精读给 `FORM_LAYOUT_BASIS_UNREAD`（warning）。**动态表单列表例外**：绑定条件、映射规则等"一行一个对象、一行多列"的动态列表/行内可编辑表格（IxProFormList）不适用单列口径——区块声明 `formList: true`（或页面 `formListBlocks` 登记区块名）后豁免；未声明时同行多字段且带行内删除/移除标记的行自动豁免。详见 11.22 表单单列布局闭环（RULE-57）。

#### 示例：表单单列（表单弹窗 / 表单抽屉）

容器形态（弹窗/抽屉）不改变表单布局口径：容器内仍是"每行一个配置项"。

```text
┌──────────────────────────────────────────────┐
│ 新建策略                              关闭 × │
├──────────────────────────────────────────────┤
│ 表单配置内容区（单列）                        │
│ 策略名称      [________________ *]            │
│ 生效范围      [请选择          ▾]             │
│ 优先级        [___]                           │
│ 生效时间      [2026-08-05 00:00]              │
├──────────────────────────────────────────────┤
│                        [确定] [取消]          │
└──────────────────────────────────────────────┘
```

### 示例：表格区

先说明表格区在页面中的相对位置、承载对象和主要操作，再按以下格式描述表格。表格上方的按钮区、筛选区和搜索区通常属于表格工具栏 toolbar，不单独拆成多个区块，而是跟随表格作为一个表格区描述。表格不仅要说明字段，还要说明每个字段的展示形式；默认展示形式为普通文本，也可以根据字段含义使用单标签、多标签、数字、可点击文本、可点击数字、图标+文字等形式。

- 表格工具栏：<按从左到右顺序说明按钮、筛选项和搜索项，如新增、批量删除、状态下拉单选、时间范围选择器、关键字输入框；列设置/分页/排序等表格组件自带能力不写入，也不绘制>
- 筛选区说明：先判断筛选方式来源，再判断筛选组件类型并描述筛选字段。
  - 如果Product Design中已经明确该业务、该页面或相似模块使用的筛选方式，必须以Product Design为准，不得自行改成其他筛选方式。
  - 如果Product Design没有说明，再根据页面复杂度判断使用平铺筛选或高级搜索框。
  - 平铺筛选：适合筛选项较少或需要高频操作的列表页；在筛选区组件说明中统一列出各独立组件名称（组件名来源见本节末“组件名来源规则”），筛选字段表格不再单独标注iDux组件名称，但需说明选项范围、默认值和匹配方式。
  - 高级搜索框：适合筛选项较多、不适合全部平铺展示的列表页；必须说明使用一个高级搜索组件（组件名来源见本节末“组件名来源规则”）承载整体筛选；内部字段不展开控件外观，筛选字段表格不再单独标注iDux组件名称，只需说明每个字段的筛选方式，例如单选、多选、模糊搜索、精确搜索、时间范围筛选。**线框图只绘制高级搜索组件本身及其在页面中的位置，筛选与搜索全部收敛在该组件内，禁止再单独绘制筛选区/查询区/过滤区行（平铺筛选项）**——IxProSearch 的筛选和搜索都集成在高级搜索组件里，重复绘制会让 Coding 阶段把平铺筛选与高级搜索各实现一遍；违反时 RULE-46 给出 `WIREFRAME_PROSEARCH_FILTER_DUPLICATE` 告警。表格工具栏相应只保留按钮类操作，不承载筛选字段。
  - 混合筛选（日期时间范围筛选组件 + 高级搜索组件并存）：日志、风险事件等页面常见"独立的日期时间范围筛选 + 高级搜索组件"形态，在页面或筛选区区块声明 `filterMode: "mixed"`，并在 `filterComponent` 写清两个组件并存（如 `日期时间范围筛选 + IxProSearch`）。该形态下两条口径叠加：**独立的日期时间范围筛选按独立筛选组件正常说明与绘制**（组件名来源、选项范围、默认值、匹配方式写入筛选说明与筛选字段表格；线框筛选区绘制该组件行、与高级搜索组件并列出现，先后顺序以已读取 Common Design 页面模板为准；线框画法按 11.39 筛选区无 label 口径——画 `[最近7天 ~ 今天]`，不写"日期时间范围筛选："前缀，组件说明在表格不受影响）；**高级搜索组件仍保留收敛口径**（内部每个筛选项只写筛选方式如单选/多选/模糊搜索/精确搜索，不展开控件外观与组件名，线框禁止把高级搜索内部筛选项再平铺一遍，违反仍触发 RULE-46）。混合模式下平铺筛选顺序校验 RULE-61 不适用（顺序真值以已读取 Common Design 页面模板为准）。
  - 当需求没有明确筛选条件时，优先根据表格字段语义自动补充查询区；不要因为需求未提到筛选条件就默认不设置筛选。自动补齐的筛选项控件类型按本节末“组件名来源规则”确定，本 Skill 不枚举组件映射规则；若字段不足以明确判断，至少补齐名称搜索、状态筛选和时间筛选。对于这类自动补齐的筛选项，需要在页面说明和页面级Coding指导里写明补齐的字段、控件类型和补齐依据，避免被误认为遗漏。若筛选项较多或需要组合管理，应在页面说明中直接使用“高级搜索框”整体描述，不要逐项展开内部筛选字段；例外：日期时间范围筛选组件与高级搜索组件并存（filterMode=mixed）时，独立的日期时间范围筛选仍需按独立筛选组件说明，仅高级搜索组件内部字段保持收敛描述。
  - 组件名来源规则：匹配 Product Design 且其 Component 层（或 coverage 中 capability 为 `component` / `pattern` 的能力）已登记该业务封装组件时，组件名与用法以 Product Design 业务组件为准，并须在页面 `codingGuide.designReferences` 登记 `source=product-design` 与对应 `ability`（未登记以 RULE-43 `ABILITY_SOURCE_NOT_REGISTERED` 阻断）；Product Design 未登记该能力时，以已读取 Common Design 组件映射表（`common-design/references/05-components/idux-component-map.md`）为准；两者均未覆盖时，标注为 AI 补齐的语义级能力描述。Product Design 已登记的 Component Reference 优先于 Common Design 通用组件，严禁一律写死为 Common Design 通用组件。组件**形态（variant）**的来源分两层、各管一段：**命名/枚举真值**以已读取的 Common Design 组件映射（`common-design/references/05-components/idux-component-map.md`，按组件锚点精读）为准——当某组件登记了多种形态（如 IxTag 的多种标签样式、IxSelect 下拉面板的搜索/新增/树/分组、单选/多选的 radio/卡片）时，须在字段 `iduxComponentForm` 写明本页选用的形态，并以 `formCandidates` 登记该组件在 Common Design 中的形态候选；**选择依据真值**以 Common Design widget patterns（`common-design/references/03-patterns/03-widget-patterns/`，按“目录级索引 + 命中控件对应文件精读”读取，Product Design 侧 pattern 文档同等可用）为准，判定依据须锚点级登记到页面 `codingGuide.designReferences` 且在 `readLedger` 命中 `status=read`（RULE-54，warning 级）。缺组件映射依据或依据未精读命中、缺 widget pattern 选择依据或依据未精读命中，分别告警 `COMPONENT_FORM_SOURCE_UNREAD`、`COMPONENT_FORM_RULE_UNREAD`；单形态组件留空 `formCandidates` 即可、零负担。禁止凭直觉自造形态，禁止未读 widget patterns 判定依据就选定形态。
- 表格字段：

| 字段名称 | 展示形式 | 组件名称 | 说明 |
| -------- | -------- | -------- | ---- |
| <字段1> | 普通文本 |  | <普通文本或数字可不写组件名称；说明字段含义、取值范围、是否可排序或空值展示规则> |
| <字段2> | 单标签/多标签 | <组件名：匹配 Product Design 已登记业务封装时以其为准，否则以 Common Design 组件映射表为准> | <状态值范围、标签颜色、状态含义或标签数量规则，例如在线/离线/告警> |
| <字段3> | 可点击文本/可点击数字 | <组件名：匹配 Product Design 已登记业务封装时以其为准，否则以 Common Design 组件映射表为准> | <点击后跳转详情、打开抽屉或打开明细列表，并说明打开容器和页面反馈> |
| <字段4> | 图标+文字 | <对应图标/徽标组件> | <图标表达含义、文字内容和悬浮说明> |

- 行内操作：<说明操作项顺序和点击结果，如查看打开详情抽屉、编辑打开表单抽屉、删除弹出二次确认；同时说明成功/失败反馈、数据变化和状态联动>
- 搜索与筛选说明：<先说明筛选方式来源；若Product Design已明确筛选方式，必须写明“沿用Product Design的筛选方式”；若为平铺筛选，在筛选区组件说明中统一列出各独立组件名称，筛选字段表格写清选项范围、默认值和匹配方式；若为高级搜索框，写清每个字段的筛选方式，例如单选、多选、模糊搜索、精确搜索或时间范围筛选；若为混合筛选（filterMode=mixed：日期时间范围筛选组件 + 高级搜索组件并存），独立的日期时间范围筛选按独立筛选组件写清组件名称、选项范围与默认值，高级搜索组件内部字段仍只写筛选方式；如果页面需要生成HTML说明书，左侧目录只用于锚点定位，不控制页面内容加载或隐藏，该要求属于HTML生成规范，不属于产品Coding实现规范>
- 分页与排序：<说明是否分页、默认排序字段、可排序字段和排序后页面反馈>
- 状态与边界说明：<说明空状态、搜索无结果、加载态、异常态、无权限态、长文本、0值、空字段等在该表格区如何展示>

### 示例：表单区

先说明表单区在页面中的相对位置、承载目标和字段分组，再按以下格式逐项描述字段。表单类区块必须说明每个字段对应的组件，不能只列字段名称。

| 字段名称 | 组件类型 | iDux组件名称 | 必填 | 默认值 | 选项/规则 | 提示信息或联动关系 |
| -------- | -------- | ------------ | ---- | ------ | --------- | ------------------ |
| <字段1> | 输入框/文本域 | <组件名：匹配 Product Design 已登记业务封装时以其为准，否则以 Common Design 组件映射表为准> | 是/否 | <默认值> | <长度、格式或校验规则> | <占位提示、错误提示、提交失败反馈或说明文案> |
| <字段2> | 单选框/复选框/下拉单选/下拉多选 | <组件名：匹配 Product Design 已登记业务封装时以其为准，否则以 Common Design 组件映射表为准> | 是/否 | <默认选项> | <具体选项；如支持下拉搜索，说明可搜索对象和匹配方式> | <选中后是否出现子配置项、影响其他字段或改变可选范围> |
| <字段3> | 开关/日期选择器/数字输入框/人员选择器/单选卡片 | <组件名：匹配 Product Design 已登记业务封装时以其为准，否则以 Common Design 组件映射表为准> | 是/否 | <默认值> | <取值范围、候选来源、状态值或可选值> | <联动关系、子配置面板、禁用条件或辅助说明> |

“组件类型”列写控件交互形态大类（人工易读：iDux 组件名对非开发读者不直观），由 HTML 生成器按 iDux 组件自动推导填充（如 IxInput→输入框、IxSelect→下拉、IxSwitch→开关）；JSON 中通常无需手填，显式填写 `component` 键时以显式值为准；未收录的英文组件留空（宁缺勿编），PD 业务封装中文名直接按组件名展示。

### 字段形态键对照（RULE-41）

不同字段形态在HTML生成器中渲染的键固定，字段内容必须写在对应形态实际渲染的键上，禁止跨形态套键；键写错会导致HTML对应列静默空白，生成前由校验器RULE-41阻断（error），内容已渲染但键写错位置时提示修正（warning）。

| 字段形态 | JSON数组 | 渲染键（内容写这里） | 禁止使用（写了不会被渲染） |
| -------- | -------- | -------------------- | -------------------------- |
| 表单字段 | `formFields` | `rules`（选项/规则）、`tips`（提示信息或联动关系） | `options`、`description` |
| 筛选字段 | `filterFields` | `options`（选项范围）、`description`（说明） | `rules`、`tips` |
| 表格字段 | `tableFields`/`columns` | `display`（展示形式）、`description`（说明） | `rules`、`tips`、`options` |

表单字段对象示例（正确键名，对应上表“选项/规则”与“提示信息或联动关系”两列）：

```json
{"name": "策略名称", "iduxComponent": "IxInput", "required": "是", "default": "-", "rules": "必填；长度不超过64字符\n仅支持中文、英文、数字与下划线", "tips": "名称在同终端组内唯一"}
{"name": "生效范围", "iduxComponent": "IxSelect", "required": "是", "default": "全部终端", "rules": "选项：全部终端\n指定终端组\n支持按名称搜索终端组", "tips": "选择指定终端组时联动展示终端组多选"}
```

预览视图中表格宽度已锁定为卡片容器宽度，单元格已开启任意字符断行（overflow-wrap:anywhere）与换行符保留（white-space:pre-line），长选项、长校验规则或长提示会按列宽自动折行，不再撑破卡片容器。多条内容必须分行书写：`rules`/`tips` 内有多条选项、规则或提示时，用换行符（JSON字符串中的`\n`）分隔，每条单独一行，预览时逐行展示；禁止在内容中书写`<br>`等HTML标签（会被转义为纯文本原样显示）。

表单字段中表示“选项/枚举/校验规则”的内容必须写入`rules`，表示“提示、错误反馈、联动关系”的内容必须写入`tips`；把内容写成`options`/`description`会造成HTML这两列空白且此前不报错，正是RULE-41要拦截的静默丢失。区块级自由文本`fields`数组中的字典字段按区块标题推定形态（含“表单”按表单键、含“表格/列表”按表格键），同样受RULE-41约束。表单字段的 `tips` 如需表达小 i，直接在“提示信息或联动关系”列按 `control-tooltip 小i：<具体文案>` 或 `abel-tooltip 小i：<具体文案>` 写明：`control-tooltip` 表示解释控件，组件放在控件右侧；`abel-tooltip` 表示解释 label，组件放在 label 右侧。小 i 文案必须写具体含义、填写方式、限制或影响，不得只写“有提示”“见原型”“待补充”等占位内容。

## 底部操作

如果有底部按钮，说明按钮文案、用途和点击反馈；提交类按钮需要说明校验规则、提交中状态、成功反馈、失败反馈和数据变化；取消或关闭按钮需要说明是否触发未保存离开确认。如果没有底部按钮，可以不输出本小节。

## 页面级AI Coding指导

<页面级AI Coding指导开头必须先输出该页面的模板契约（templateId、navigationType、templateSource、模板必需区域、区域顺序、底部操作契约），作为AI Coding必须继承的模板结构硬约束；随后以开发项为单位输出，使用“编号、开发对象、开发方式、复用与代码映射、实现要求、完成判定”六列表格；开发项必须使用固定JSON结构（id/scope/name/mode/mappingRef/mappingStatus/target/requirements/acceptanceCriteria等），页面codingGuide固定为pageContext+implementationRules+items+mockContract+stateContract+acceptanceCriteria+outOfScope，详细字段规范见Coding指导与执行规范。若该页面有单独实现要求，写组件、Mock数据、状态更新和复用代码建议。总结性AI Coding指导放在HTML总览页。页面级AI Coding指导必须引用页面内容区块说明中的交互、状态值、筛选范围和表单选项，不另起一套规则。>

已有页面增量修改时，页面级 AI Coding 指导在模板契约之后、开发项之前展示与页面内容区块相同的 `changeScope`，并在 `implementationRules` 写入固定边界声明。开发项只实现 `add` / `modify` / 明确的 `remove`；`preserve` 为禁止改动范围。页面验收标准必须覆盖保留区域无非需求改动、新增内容位置正确、修改区块整块一致、原有容器关键操作继续可用。

如果页面内容区块中简要使用了Product Design或已有代码中的功能点实现，需要在页面级AI Coding指导中补充关联说明，说明命中的设计依据、在当前页面中的使用位置、复用对象、开发方式和编码注意点。页面级AI Coding指导优先从Product Design、业务设计文档或业务相关输入中查找页面、菜单模块、公共组件和功能链路的映射关系，再决定复用对象与开发方式。不要把业务设计文档全文复制进页面内容区；页面内容区只写必要入口、触发效果和展示/校验规则，详细编码指引放在页面级AI Coding指导中。
```

## 9. HTML说明书结构

HTML说明书标题必须是“XX需求设计说明书”。HTML采用“Markdown源文 + 预览视图”双模式：Markdown源文包含完整设计说明书，所有总览和页面内容默认全部展开；左侧目录只负责锚点定位，不做点击后才加载页面，不隐藏页面主体内容。页面提供“源文/预览”切换按钮，预览视图仅用于人类审阅。

左侧目录只包含：总览和页面目录。禁止在HTML目录中放待确认问题、独立的交互与逻辑规则页或独立的Coding指导页。

页面目录必须按页面层级结构展示，而不是扁平罗列；页面名称必须带页面ID，格式为`页面ID-页面名称`。例如：

```text
- 总览
- P001-防火墙策略管理
  - P002-新增防火墙策略
- P003-防火墙规则组
  - P004-新增防火墙规则组
    - P005-新增防火墙规则
```

右侧内容规则：

- 点击“总览”：展示需求概括、导航结构、页面总览表、需求项落位清单和总览AI Coding指导；页面总览表必须展示导航路径、变更方式、交付方式和本次修改，所有需要开发的已有页面修改均作为独立行出现；需求项落位清单必须可直接看出目标表面、交付方式、目标页面/区块与落点。
- 点击具体页面：以一列结构展示页面目标、页面基础信息、页面内容区块、底部操作和页面级AI Coding指导；页面类型不要作为标题旁标签展示，必须与页面布局放在同一个“页面基础信息”区域，且须同时展示页面类型中文名与页面模板 ID（格式：中文名（模板 ID：xxx）），导航位置必须在页面基础信息中用“一级导航、二级导航、三级导航、Tab页面”表格展示。已有页面必须在页面基础信息和页面级 Coding 指导中展示既有页面身份；data-only 必须展示专门的编码限制。
- 交互与逻辑规则必须整合到对应页面的内容区块说明中：属于P001的搜索筛选、排序分页、状态值、空状态和列表操作写在P001的表格区或概览区说明中；属于新增弹窗的表单校验、下拉选项、提交反馈和二次确认写在新增弹窗的表单区或底部操作说明中。禁止在页面内再单独生成“页面内关键交互”或“页面交互与逻辑规则”章节。
- Coding指导按层级放置：总览AI Coding指导写全局复用策略、全局Mock数据、全局编码约束和页面开发顺序；页面级AI Coding指导开头输出模板契约（templateId/templateSource/模板必需区域/区域顺序/底部操作契约），随后写单个页面的开发项编码指导表、页面级Mock数据要求和页面级补充说明。

## 10. 自检规则

- 对话框主体是否只输出到页面总览表，之后只给待确认问题、HTML文件路径和简短说明。
- Demo范围是否过滤掉线下流程、外部系统、技术实现和商业背景。
- 用户提到已有模块、参考模块或当前存在Demo代码环境时，是否读取相关代码作为页面拆解、交互说明和Coding指导输入。
- 待确认问题是否控制在10个以内，且每个问题包含影响范围和当前默认假设。
- 页面总览表中的页面ID、页面名称、页面类型（Common Design 中文名）和HTML逐页说明是否一致；已有页面修改行是否写清 `navigationPath`、`changeMode=modify-existing`、`deliveryMode` 与 `changeSummary`，是否不存在表格外自由文本承载开发范围。
- 页面集合是否为 Step 4 已确认的冻结基准清单的逐项展开（`overview.pageOverview` 与基准原样一致、`pages` 与之一一对应），是否存在对话框已确认但说明书被遗漏或弱化的页面/功能。
- HTML中每个页面是否包含页面区块、字段展示、按钮、可点击操作和点击结果。
- HTML中搜索、筛选、重置、分页、排序是否已整合到对应页面的表格区、工具栏或相关内容区块说明中。
- HTML中新增、编辑、删除、处置、启用、禁用等操作是否已整合到对应页面的区块说明或底部操作中，并写清校验、反馈和状态变化。
- HTML中高影响操作是否有二次确认。
- HTML中空状态、加载态、异常态、无权限态和极端数据是否覆盖。
- HTML中Mock数据是否覆盖主要状态和边界情况。
- HTML说明书是否包含标题、左侧目录、总览页和按页面层级组织的逐页内容；是否没有把待确认问题、全局交互规则页或独立Coding指导页放入HTML目录。
- 代码可用状态是否标记并写入 Design Context；`partial` / `unavailable` 状态下是否未虚构真实代码对象，语义级对象是否标记“Coding 阶段待核验”。
- 属于已有业务主题或页面体系时，是否已把真实参考页面作为视觉基线并写入 Design Context 和页面总览。
- 每个页面是否已绑定标准 templateId（或 custom 模板且含 baseTemplateId、customReason、overrideSource、overrideJustification），并填写 templateContract；是否使用了未注册页面类型名称；页面 type、templateId、layout、sections、wireframe、footerActions、componentContract、codingGuide 是否形成闭环；页面 templateContract 是否登记 `templateBase`（common/product）与 `productTemplateRef`（`templateBase=product` 时非空且可定位到 Product Design 模板文档原文），页面模板来源判定是否在 HTML 生成前完成并依据原文。
- 结构化 wireframe 是否作为唯一可信来源（templateId/navigationType/shell/regions/variants 完整）；多步骤或 Tab 页面是否包含主结构图和每个步骤/Tab 一张完整变体图，变体是否保留公共页面外壳；footerActions 对齐与按钮顺序是否与模板契约一致或已有 override 记录；wireframe.ascii 底部操作区是否已按模板 buttonOrder 绘制模板按钮（不得只画关闭或漏画主操作），底部自定义按钮是否已声明 override；`regions[].position` 相对顺序是否与 wireframe.ascii 区域首次绘制行序一致、页面级单例控件与内容区域是否未重复绘制、内容行右边界是否对齐；`templateContract.override.enabled=true` 时是否已放宽必需区域/区域顺序/必需组件/表格语义断言并在 `override.source` 登记覆盖来源；纯字符串 wireframe 是否已进入 legacy 警告。
- `changeMode=modify-existing` 的页面是否在页面内容区块与页面级 AI Coding 指导同时展示既有页面身份和增量边界；`changeScope.preserve` 是否非空；普通增量 add/modify/remove 是否至少一项非空，data-only 是否改为 dataVariants 非空且 add/modify/remove 全空；线框是否保留真实容器骨架和关键操作并使用对应边界标记（RULE-74/78/79）。
- requirementCoverage 是否逐项覆盖主需求与补充需求，并在总览可见；已有页面、Tab、区块、组件是否未误登记为新页面（RULE-77）。
- 表单/筛选中带固定选项的下拉类字段，是否在选项单元格逐项完整列出全部选项、未使用“等/例如/…”只举例；页面是否以 `requirementOptionSets` 声明固定选项字段的完整选项集并被 RULE-48 校验（缺失阻断、截断指纹告警）；需求源枚举表含分组/层级列时是否保留该维度（声明 `dimension=group/hierarchy` 或 `sourceColumns` ≥2 列），选项单元格未被压成单层列表（压平以 OPTION_DIMENSION_LOST 告警），且承载该维度的控件形态已按 RULE-54 依 widget patterns 判定并登记依据。
- 详情页是否已确认顶部概览卡片/对象摘要字段与下方详情描述列表不重复（概览卡片已展示字段不再进描述列表）；是否以 `detailSummaryFields` 声明概览字段、必要时用 `detailDedupExempt` 说明有意重复（RULE-49）。
- 详情页是否已确认顶部概览卡片/对象摘要的**操作按钮**（编辑/重启/删除等对象级操作）未在底部按钮栏（`footerActions`）重复出现（概览卡片承载对象级操作、底部按钮栏只保留关闭/上一个/下一个/取消/确定）；必要时以 `detailActionDedupExempt` 说明有意重复（RULE-58）。
- 所选模板是否在注册表声明 `detailSummaryCard`；若声明，对象摘要区块是否结构化映射图标、对象名称标题、辅助信息与右侧操作位置，主线框及每个完整 Tab 变体是否均画成独立 `IxCard`，而非压平成一行对象摘要（RULE-76）。
- 按钮/可点击操作是否已改为表格（操作/触发方式/使用组件/文案或字段/Demo反馈/来源）？高影响操作（可配置+自动识别）是否写明确认文案（text 整句或 confirmMessage 结构，缺失阻断）；confirmMessage 主信息/辅助信息是否分写（primary 缺失阻断）；涉及二次确认或局部面板的操作是否写清组件与文案/字段；组件与文案来源是否优先取自 Product Design（其次 Common Design）的 pattern 并登记锚点、未由 AI 自拟（RULE-50）。
- 线框图中表格关联按钮（批量操作、子功能入口等）是否统一绘制在表格区左上角工具栏，未出现在表格框下方或工具栏之外的区域（RULE-51）。
- PRD 点名的每个入口挂载点是否已在 `requirementEntryPoints` 逐条声明；in-scope 入口是否落到宿主页面区块操作或 `operations` 并绘入宿主线框图；out-of-scope 宿主是否已在 `entryHosts` 登记（含 Tier1 精读、宿主线框图、开发项）；宿主为既有页面时是否已建立其既有形态视觉基线（RULE-52）。
- 定位到既有页面（入口宿主、复用/相似页面）时是否登记了可核验的身份证据（逐级导航路径 + 路由/菜单标识 + 标题 + 命中代码实体 + 命中依据）；是否未以文件名/目录名作为定位依据；是否对形近候选逐条排除、是否与 PRD 声明路径对证末级语义（RULE-53）。
- 多形态组件（在已读取的 Common Design 组件映射中登记了多种形态，如 IxTag 多种标签样式、IxSelect 下拉面板的搜索/新增/树/分组、单选/多选的 radio/卡片）是否在 `iduxComponentForm` 写明本页选用的形态（支持"形态+增强项"两段式，主值须在候选内），并以 `formDecision` 写明判定结论（含所选形态名）；`formCandidates` 取自组件映射的登记形态；形态的**选择依据**是否已按命中的 `03-patterns/03-widget-patterns/` 判定小节读取并锚点级登记（`designReferences` + `readLedger` 命中 `status=read`）；声明了 `formCandidates`（>1）却未选形态、所选形态主值不在候选内、缺 `formDecision` 判定结论、`formDecision` 未引用所选形态、缺组件映射依据、缺 widget pattern 选择依据（或依据未精读命中）会被 RULE-54 告警（warning）。
- 表单承载页（配置表单页、下钻步骤条配置页、表单弹窗、表单抽屉，或含表单配置区块的页面）的线框是否**单列**——每行一个配置项、label 在左控件在右且水平同一行，未把两个及以上配置项画在同一行（含 variants 图）；表单布局依据（Common Design 表单规范）是否已锚点级登记并精读；一行多配置项以 FORM_LAYOUT_MULTI_COLUMN 告警、label 与控件不同行以 FORM_LAYOUT_LABEL_NOT_INLINE 告警、依据未登记或未精读以 FORM_LAYOUT_BASIS_UNREAD 告警（RULE-57，均 warning）。
- 需求延伸容器（按钮点击/表格字段点击/详情字段点击/行操作/导入导出触发的弹窗、抽屉、子页面）若命中 Product Design 业务封装组件或代码已知业务封装功能，是否**未单独描述该容器**：不画线框图、不写页面内容区块与底部操作，只在宿主页面写明"点击 X 打开 Y（复用 <组件名>，不单独绘制）"，并把复用组件登记为开发项与依据；未按此降级而自绘的会以 REUSE_CONTAINER_OVER_DESCRIBED 阻断（RULE-59，其余为 warning）；需求直接点名的页面不受此口径影响，必须完整产出。

## 11. 设计闭环自动校验

设计闭环用于防止已确认的页面、容器、操作、需求入口、Tab 与增量修改边界在设计说明书生成过程中丢失，并在 HTML 生成前阻断结构不完整的说明书。校验由 `scripts/validate_demo_spec.py` 执行（RULE-01 ~ RULE-74；其中 RULE-74 为已有页面增量修改边界闭环），生成器 `scripts/generate_demo_spec_html.py` 在 strict 模式下遇到 error 即阻断生成。

### 11.1 页面清单闭环（RULE-28）

- `overview.pageOverview` 是已确认页面/容器清单（manifest），每项可声明 `containerType`（page/modal/drawer）。
- 页面对象必须位于 `pages` 顶层，每个页面、弹窗、抽屉都是 `pages` 数组的独立元素；`children` 仅用于表达归属关系，只允许写子容器 ID（字符串），禁止在 `children` 中内嵌完整页面设计对象（内嵌对象会被 RULE-35 阻断）；校验展开全部 `pages` 元素与 `pageOverview` 对比。
- 页面对象可通过 `containerType` 显式声明容器类型；未声明时按 templateId 推断（含 `modal` 为弹窗、含 `drawer` 为抽屉、其余为页面）。
- 校验项（error 阻断 / warning 提示）：
  - 已确认页面/容器在 pages 缺失 -> MANIFEST_PAGE_MISSING（error）
  - pages 存在总览未列出的页面 -> MANIFEST_EXTRA_PAGE（error）
  - 页面总览 ID 重复 -> MANIFEST_DUPLICATE（error）
  - 同 ID 的 name / type / containerType 不一致 -> MANIFEST_METADATA_MISMATCH（error）
  - 弹窗/抽屉容器没有任何入口（无 open-container 操作引用且无文本引用）-> ORPHAN_CONTAINER（已确认容器 error，未确认容器 warning）
  - 需求/规范明确列出的字段（requirementFieldNames）未落入对应区块字段数组（tableFields/formFields/filterFields/cardFields 等）、无 excludedFields 排除原因、也无 mergedFields 合并承载声明 -> REQUIRED_FIELD_MISSING（error，RULE-36）；mergedFields 声明的 into 目标未全部命中本页面实际落位字段（拼错/指向被排除字段/为空）-> MERGED_FIELD_TARGET_MISSING（warning，合并声明无效，该字段仍按缺失阻断，见 11.37）
  - 固定选项型下拉声明的完整选项（requirementOptionSets）未全部落入表单 `rules` 或筛选 `options` 单元格 -> REQUIRED_OPTION_MISSING（error）；声明字段不存在 -> OPTION_FIELD_NOT_FOUND（error）；未声明选项集的选择类字段选项单元格出现 等/例如/如：/… 截断指纹 -> OPTION_TRUNCATION_MARKER（warning，RULE-48）；需求源枚举表含分组/层级列（声明 `dimension=group/hierarchy` 或 `sourceColumns` ≥2 列）但选项单元格被压成单层列表、未保留该维度 -> OPTION_DIMENSION_LOST（warning，RULE-48）
  - 详情类页面中，概览卡片/对象摘要已展示字段（detailSummaryFields 声明，或 cardFields/摘要型区块启发式）又在详情描述列表重复出现 -> DETAIL_FIELD_DUPLICATE（warning）；同一详情描述列表内字段名重复 -> DETAIL_FIELD_DUPLICATED_IN_LIST（error，RULE-49）
  - 页面含概览卡片/对象摘要区块且该区块声明 `actions` 时：概览卡片已承载的对象级操作（编辑/重启/删除等）又出现在底部按钮栏 `footerActions` -> DETAIL_SUMMARY_ACTION_DUPLICATE（warning，RULE-58；按操作名同义归一比较，`detailActionDedupExempt`/`excludedActions` 豁免）
  - 声明复用业务组件的需求延伸容器（`reuseBusinessComponent.decision=reuse`）仍自绘线框/区块字段/底部操作 -> REUSE_CONTAINER_OVER_DESCRIBED（**error**，RULE-59）；复用依据未锚点级登记或未精读命中、`basis=code` 缺 `codeEvidence` -> REUSE_BASIS_UNREAD（warning）；宿主页面未交代复用 -> REUSE_HOST_NOTE_MISSING（warning）；`trigger` 非法 / `hostPageId` 缺失或不在范围 / 容器无宿主入口 -> REUSE_SCOPE_INVALID（warning）；容器已有宿主入口且已引用 Product Design 业务组件依据却未声明复用 -> REUSE_CANDIDATE_UNMARKED（warning）
  - 高影响操作缺二次确认文案 -> ACTION_CONFIRM_TEXT_MISSING（error）；涉及二次确认/局部面板但缺组件、或声明组件却无文案/字段 -> ACTION_COMPONENT_MISSING / ACTION_CONTENT_MISSING（warning）；组件/文案来源缺失、标为 ai-fill、缺锚点或取值非法 -> ACTION_SOURCE_NOT_TRACED（warning）；操作行缺名称 -> ACTION_NAME_MISSING（warning，RULE-50）
  - 线框图中表格关联按钮（批量操作/子功能入口等）绘制在表格框下方 -> TABLE_BUTTON_MISPLACED（warning）；批量操作按钮未置于表格区左上角工具栏 -> TABLE_ACTION_NOT_IN_TOOLBAR（warning，RULE-51）
  - 表单承载页（配置表单页/下钻步骤条配置页/表单弹窗/表单抽屉，或含表单配置区块）线框 ascii（含 variants）同一行出现 >=2 个已声明表单字段 -> FORM_LAYOUT_MULTI_COLUMN（warning）；字段名与控件不在同一行（label 独占一行、控件在下一行）-> FORM_LAYOUT_LABEL_NOT_INLINE（warning）；表单布局依据（Common Design 表单规范）未锚点级登记或未在 readLedger 命中 status=read -> FORM_LAYOUT_BASIS_UNREAD（warning，RULE-57）
  - coverage/capabilitySweep 声明 appliesTo 却未命中任何页面 -> TEMPLATE_COVERAGE_UNAPPLIED（warning）；templateSource/layoutSource/组件来源引用已废弃旧模板 ID -> LEGACY_TEMPLATE_ID_REF（warning，RULE-56）

```json
"overview": {
  "pageOverview": [
    {"id": "P01", "name": "策略列表", "type": "基础表格页", "containerType": "page"}
  ]
}
```

### 11.2 操作目标闭环（RULE-29）

- 页面级 `operations` 数组声明结构化操作，`action` 区分：`open-container`、`confirm`、`download`、`refresh`、`delete`、`batch-delete`、`disable`、`enable`、`revoke`、`submit`、`navigate`、`close`、`other`。
- `open-container` 必须声明 `targetPageId` 与 `targetContainerType`；目标页面必须存在且容器类型匹配。
- `delete` / `batch-delete` / `disable` / `enable` / `revoke` 等高风险操作必须 `confirm: true` 并附 `confirmConfig`。
- 校验项（error 阻断 / warning 提示 / info 说明）：
  - open-container 缺 targetPageId 或目标页面不存在 -> OPERATION_TARGET_MISSING（error）
  - targetContainerType 与目标页面实际容器类型不一致 -> OPERATION_CONTAINER_TYPE_MISMATCH（error）
  - 高风险操作缺少二次确认 -> OPERATION_CONFIRM_MISSING（error）
  - 未知 action -> OPERATION_ACTION_UNKNOWN（warning）
  - action 为 other -> OPERATION_ACTION_OTHER（info，需人工核验）

```json
"operations": [
  {"id": "OP01", "action": "open-container", "label": "批量编辑主机资产", "trigger": "工具栏按钮",
   "targetPageId": "P02", "targetContainerType": "modal", "confirm": false},
  {"id": "OP02", "action": "delete", "label": "删除", "trigger": "行内操作", "confirm": true,
   "confirmConfig": {"title": "确认删除该策略？", "level": "danger"}}
]
```

### 11.3 Tab 变体闭环（RULE-30，条件式）

- 仅当页面显式声明 `tabs` 且数量 >= 2 时强制 Tab 变体闭环；单内容 Tab 页面或普通详情页仍可使用单张 wireframe。
- 页面级 `tabs` 数组：每项 `tabId` 唯一、`name` 为 Tab 名。
- `wireframe.variants` 每项通过 `tabId` 关联 Tab；数量必须与 tabs 一致，每个 Tab 有对应 variant，不允许孤立 variant。
- 每个 variant 必须保留公共页面外壳（preserveRegions 包含 title-bar / drawer-shell / modal-shell / object-summary / tab-bar / footer 等外壳区域），并有非空 `changedRegions` 与足够长度的 ascii 线框图，禁止只有空壳或简单文本。
- sections 通过 `tabId` 绑定所属 Tab，保证 sections、tabs、variants、wireframe.regions 可互相追踪。
- 校验项（error 阻断 / warning 提示）：
  - tabId 缺失 -> TABS_ID_MISSING（error）
  - tabId 重复 -> TABS_ID_DUPLICATE（error）
  - variants 数量与 tabs 不一致 -> TABS_VARIANT_COUNT_MISMATCH（error）
  - Tab 无对应 variant -> TABS_VARIANT_MISSING（error）
  - variant.tabId 不存在于 tabs -> TABS_ORPHAN_VARIANT（error）
  - variant 缺少公共页面外壳 -> TABS_VARIANT_NO_SHELL（error）
  - variant 缺少当前 Tab 内容区 -> TABS_VARIANT_NO_CONTENT（error）
  - section 绑定不存在的 tabId -> TABS_SECTION_INVALID（error）
  - 多 Tab 页面 section 未绑定 tabId -> TABS_SECTION_UNBOUND（warning）

```json
"tabs": [
  {"tabId": "tab-overview", "name": "概览"},
  {"tabId": "tab-source", "name": "来源与识别依据"}
],
"wireframe": {
  "templateId": "detail-drawer",
  "variants": [
    {"tabId": "tab-overview", "preserveRegions": ["title-bar", "object-summary", "tab-bar", "footer"],
     "changedRegions": ["tab-content"], "ascii": "┌────────────────────────────┐\n│ 标题栏：对象详情     [关闭] │\n├────────────────────────────┤\n│ 对象摘要：对象A 关键属性    │\n├────────────────────────────┤\n│ Tab行：概览 | 来源          │\n├────────────────────────────┤\n│ 概览内容：                  │\n│ 字段1  值1                 │\n│ 字段2  值2                 │\n├────────────────────────────┤\n│                [关闭]│\n└────────────────────────────┘"},
    {"tabId": "tab-source", "preserveRegions": ["title-bar", "object-summary", "tab-bar", "footer"],
     "changedRegions": ["tab-content"], "ascii": "┌────────────────────────────┐\n│ 标题栏：对象详情     [关闭] │\n├────────────────────────────┤\n│ 对象摘要：对象A 关键属性    │\n├────────────────────────────┤\n│ Tab行：概览 | 来源          │\n├────────────────────────────┤\n│ 来源内容：                  │\n│ 来源类型  自动识别          │\n├────────────────────────────┤\n│                [关闭]│\n└────────────────────────────┘"}
  ]
},
"sections": [
  {"title": "概览", "type": "overview", "tabId": "tab-overview", "description": "对象概览指标"},
  {"title": "来源与识别依据", "type": "descriptions", "tabId": "tab-source", "description": "识别依据描述列表"}
]
```

### 11.4 页面级 Coding 闭环（RULE-31）

- 每个页面的 `codingGuide.pageContext.pageId` 必须等于页面 ID。
- 每个页面 `codingGuide.pageItems` 至少包含 1 个稳定 Coding item；item 若声明 `pageId` 必须等于所属页面 ID；item ID 在页面内唯一。
- 校验项（error 阻断）：
  - pageContext.pageId 与页面 ID 不一致 -> CODING_PAGE_CONTEXT_MISMATCH
  - 页面无任何 Coding item -> CODING_NO_ITEMS
  - Coding item ID 重复 -> CODING_ITEM_DUPLICATE
  - item.pageId 与所属页面不一致 -> CODING_ITEM_ORPHAN

```json
"codingGuide": {
  "pageContext": {"pageId": "P01", "summary": "策略列表页 Coding 上下文"},
  "pageItems": [
    {"id": "P01-C01", "scope": "table-page", "name": "策略列表", "mode": "reuse-framework",
     "mappingRef": "M01", "mappingStatus": "verified",
     "target": {"path": "src/pages/policy/list.vue", "export": "PolicyList"},
     "requirements": ["保留表格工具栏、表格、分页结构"]}
  ]
}
```

### 11.5 错误码与严重级别

- error：设计闭环缺失，禁止生成 HTML（strict 模式阻断）。
- warning：设计质量风险，不阻断 HTML 生成。
- info：AI 补齐或待核验说明，仅提示。

### 11.6 线框图绘制质量闭环

防止"线框图没有画、只有几个字"或"完全没有按照页面模板绘制"的问题。校验器验证的是结构化 regions，同时必须验证实际绘制的 `ascii` 图：

- `ascii` 必须按模板绘制，禁止用一句话或几个字代替线框图。
- 绘制完整性（error）：
  - ascii 内容过短（< 8 字符）-> WIREFRAME_ASCII_TOO_SHORT
  - ascii 未覆盖模板必需区域（匹配到的区域绘制关键词少于 2 个）-> WIREFRAME_ASCII_NOT_DRAWN
  - ascii 是区域标签罗列（每行一个"区域名：内容"、无右竖线闭合、大量分隔线）-> WIREFRAME_ASCII_LABEL_LIST（分隔线判定兼容 `+---+` 与 box-drawing `┌─┐` / `├─┤` / `└─┘` 两种字符画风格）
- 模板必需区域逐区域对账（warning）：模板 `requiredRegions` 中除纯外壳区域（global-navigation、drawer-shell、modal-shell 等，无文字标签预期）外的每个内容性区域，ascii 中都应有绘制痕迹（区域名出现在带框线行上，行级判定同 regions 一致性口径）；缺失给 WIREFRAME_TEMPLATE_REGION_MISSING（warning，RULE-32）。此前"画了 2 个必需区域即放行"的低保底放过了详情概览卡片（object-summary）等低频区域的漏画与画偏，逐区域对账后每个模板必需区域（标题栏/筛选/工具栏/表格/分页/对象摘要/详情内容/步骤条/Tab/底部操作等）均被存在性检查覆盖。
- 绘制与 regions 一致性（warning）：
  - regions 声明了内容性区域（筛选、表格、分页、工具栏、表单、概览、步骤、对象摘要、Tab 内容、底部操作等），但 ascii 中没有任何对应绘制痕迹 -> WIREFRAME_REGION_NOT_DRAWN
- 绘制区域关键词（REGION_ASCII_KEYS）与模板区域对应：标题栏/筛选/工具栏/表格/分页/表单/弹窗/抽屉/摘要/步骤/Tab/底部操作等；纯结构区域（global-navigation、modal-shell、drawer-shell、title-bar）不参与该一致性检查。校验按行/邻域判定：结构化 ascii 中区域关键词须出现在含框线字符（`│`/`|`/`─`/`┌` 等）的行上，纯字符串 ascii 退化为按分隔符分段匹配，避免整段文本顺带提及即算"已绘制"。
- HTML 生成时若 ascii 过短或无区域绘制痕迹，线框区块渲染提示，提醒检查。
- 线框图样式来源：模板结构与线框样式一律以运行时可读取的 Common Design 页面模板文档（如 02-template/01-page-types.md）为准，本 Skill 不保存页面模板线框图参考。
- 单对象详情概览卡片绘制口径：只对模板注册表声明 `detailSummaryCard` 的模板启用（当前 Common Design 为下钻详情页与详情抽屉；日志详情抽屉默认不启用）。线框必须以**已精读的 Common Design `01-page-types.md#21-单对象详情概览卡片` 原文线框**为蓝本，将其画成独立 `IxCard`，并可辨识地呈现左侧对象图标、中部“对象名称标题首行 + 辅助信息次行”和右侧操作区。禁止压平成“对象摘要：xxx”的单行文字，也禁止自由发挥成统计卡行、描述列表、三列指标卡或表格。卡片内容映射写入对象摘要区块 `detailSummaryCard`，字段去重继续使用 `detailSummaryFields`/`cardFields`（RULE-49），操作清单继续使用同区块 `actions`（RULE-50/58）；结构与内容并行对账，详见 11.43（RULE-76）。
- 入口挂载点绘制约定：当顶层声明 `requirementEntryPoints` 时，in-scope 入口必须在宿主页面线框图中绘制触发元素（按钮/行内操作）与打开容器关系；out-of-scope 宿主**不重绘宿主线框图**，改为在 `entryHosts[].wireframe` 登记一行宿主落位说明（宿主内位置 + 触发元素 + 打开容器 + 编码要求），入口清单与落位说明由 HTML 生成器渲染进设计说明书（见 11.27 与 3 号文档入口清单口径），防止编码阶段遗漏宿主落位信息（RULE-52 `ENTRY_NOT_DRAWN`）。

数据示例（合法完整线框图）：
```text
┌──────────────────────────────┐
│ 标题栏：事件分析   [导出][刷新]│
├──────────────────────────────┤
│ [筛选] 风险等级 时间范围 [查询]│
│ ┌──────────────────────────┐ │
│ │ 事件名称 | 风险等级 | 操作 │ │
│ │ 事件A    | 高       | 详情 │ │
│ └──────────────────────────┘ │
│ 上一页 1 2 3 下一页            │
└──────────────────────────────┘
```

### 11.7 表格与详情字段一致性闭环（RULE-38）

表格展示部分字段、详情展示完整字段时，表格字段与详情字段必须保持一致：表格页 `tableFields` 中展示的每个字段，都必须在对应详情容器页的字段数组（`detailFields`/`cardFields`/`fields`/`tableFields` 等）中存在对应项，防止"表格有、详情没有"或表格与详情字段对不上的情况。Common Design 已明确"表格展示的字段与详情抽屉字段保持一致"规则，本校验作为自动兜底。

- 详情容器识别：表格页 `operations` 中 `action=open-container` 且目标为详情类容器（页面 type 含"详情"，或 `templateContract.templateId` 含 `detail`，如 `detail-drawer`/`log-detail-drawer`/`page-detail-drilldown`），以及 `children` 挂载的详情容器；表格页无详情容器时不校验（非"表格有详情"场景）。
- 字段匹配：字段名去除空格/下划线/括号等符号后精确匹配，或一方包含另一方（双方长度 >= 2）视为对应。
- 校验项（error 阻断）：
  - 表格展示的字段在关联详情容器中不存在 -> TABLE_DETAIL_FIELD_MISMATCH（error，RULE-38）

```json
"operations": [
  {"id": "OP01", "action": "open-container", "label": "查看详情", "trigger": "行内操作",
   "targetPageId": "D01", "targetContainerType": "drawer", "confirm": false}
]
```

表格页 `tableFields` 中展示的每个字段必须能在 D01 的 `detailFields`/`cardFields`/`fields`/`tableFields` 中找到对应；缺失时阻断 HTML 生成。

### 11.8 表格标签使用约束闭环（RULE-39）

Common Design 已明确标签（IxTag）样式使用约束：同一个表格内标签使用数量受限、样式需克制，配额优先留给需要凸显的重要业务状态。本校验作为自动兜底（双重检查），按"表格区块"（sections 中带 `tableFields` 的区块 + 页面级 `tableFields`）逐块统计：

- 标签字段识别：字段 `iduxComponent` 为 `IxTag`（含 `IxBadge/IxTag` 等组合，排除选择类组件），或 `component`/`display` 含"标签"（如"单标签/多标签"）。
- 标签样式识别：从字段 `display`/`description`/`style`/`tagType`/`tagStyle` 文本中匹配样式关键词——"深色/dark"为深色标签、"icon/图标/带图标"为 icon 标签、"点状/状态点/dot"为点状标签、"浅色/light"为浅色标签。
- 校验项（error 阻断）：
  - 同一表格内标签使用数量 > 5 -> TABLE_TAG_COUNT_EXCEEDED（error，RULE-39）
  - 深色/icon/点状标签各自出现次数 > 1 -> TABLE_TAG_STYLE_OVERUSED（error，RULE-39）
  - 浅色标签出现次数 > 2 -> TABLE_TAG_STYLE_OVERUSED（error，RULE-39）
- 校验项（warning 提示，双重检查盲区与配额优先级）：
  - 同一表格内存在 >= 2 个标签字段且样式未标注 -> TABLE_TAG_STYLE_UNSPECIFIED（warning，RULE-39），提示补充样式标注以便自动校验"同一样式仅允许 1 次"
  - 中性描述字段（如资产类型、IP、域名、端口、路径、地址、主机、编号等）使用标签组件 -> TABLE_TAG_NEUTRAL_FIELD（warning，RULE-39），提示标签配额优先留给风险等级、处置状态/启用禁用状态、本身命名为"标签"的字段，中性字段改用普通文本或等宽文本

```json
"tableFields": [
  {"name": "风险等级", "display": "深色标签", "iduxComponent": "IxTag", "description": "高/中/低"},
  {"name": "处置状态", "display": "状态点+文字", "iduxComponent": "IxBadge/IxTag", "description": "待处置/处理中/已处置"}
]
```

同一表格内深色标签仅 1 个、点状标签仅 1 个，未超过配额；若再增加深色或点状标签字段，会被 RULE-39 阻断。

### 11.9 需求理解与页面设计追溯（RULE-42）

生成 HTML 前，页面设计与需求理解模型必须双向可追溯，防止只按需求字面翻译、页面与用户要完成的业务任务脱节。追溯要求：

- 每个页面必须关联至少一个业务任务：页面对象写入 `taskRefs`（引用 `requirementUnderstanding.tasks` 的任务 id），并写明 `businessObject`（承载的业务对象）与 `pageDecisionPurpose`（该页面帮助用户完成什么决策/任务）。
- 每个核心业务任务必须有页面承载：`requirementUnderstanding.tasks` 中的任务 id 必须至少被一个页面的 `taskRefs` 引用；任务应具备完整定义（角色、触发、对象、动作、判断信息、结果、状态、异常），缺少核心动作会被拦截。
- 每个核心动作必须有结果反馈：任务定义了 `action` 但未定义 `outcome`（成功/失败/部分成功及状态变化）时，页面无法表达结果，会被拦截。
- 页面区块必须说明服务哪个判断点：区块写入 `informationPurpose`（支撑哪项判断）与 `decisionPoint`（触发哪个动作分支/决策），用于验证信息层级服务于用户任务。
- 关键字段必须说明用途：字段字典写入 `fieldRole`，取值 `identify`（识别信息）/ `judge`（判断信息）/ `precondition`（操作前置）/ `result`（结果反馈）；声明了判断点的区块内字段缺少 `fieldRole` 给 warning。
- AI 推导字段必须标记来源：AI 补齐的字段、区块或内容写入 `source: "ai-fill"`，合法来源标记为 `requirement` / `product-design` / `common-design` / `code` / `ai-fill`；显式声明的来源值非法给 warning。
- 未解决的业务事实不得写入 HTML 作为确定设计：`requirementUnderstanding.status` 必须为 `resolved`，`needs_confirmation` / `blocked` / 缺失时阻断 HTML 生成，先完成 SKILL.md Step 1.5 的确认（见 07-requirement-understanding.md）。

自动校验 RULE-42（条件式启用：顶层声明 `requirementUnderstanding` 或任一页面带 `taskRefs` 时触发；历史未建模格式不误伤）：

| 场景 | 级别 | errorCode |
|---|---|---|
| 页面带 `taskRefs` 但顶层缺少 `requirementUnderstanding` 模型 | error | REQ_TRACE_MODEL_MISSING |
| `requirementUnderstanding.status` 缺失或非 `resolved`（未解决的业务事实写入 HTML） | error | REQ_TRACE_STATUS_NOT_RESOLVED |
| 页面没有 `taskRefs` 或为空 | error | REQ_TRACE_NO_TASK_REF |
| 已建模业务任务没有任何页面 `taskRefs` 引用 | error | REQ_TRACE_TASK_UNBOUND |
| 任务缺少核心动作定义 | error | REQ_TRACE_TASK_INCOMPLETE |
| 任务有核心动作但没有结果反馈（`outcome` 为空） | error | REQ_TRACE_ACTION_NO_OUTCOME |
| 声明判断点的区块内字段未说明用途（缺 `fieldRole`） | warning | REQ_TRACE_FIELD_NO_PURPOSE |
| `fieldRole` 显式声明的值非法 | warning | REQ_TRACE_FIELD_ROLE_INVALID |
| `source` 显式声明的值非法 | warning | REQ_TRACE_SOURCE_INVALID |

### 11.10 设计依据一致性（RULE-43）

条件式启用：顶层声明 `designContext` 时触发；历史未声明 `designContext` 的 JSON 不启用（不误伤）。

本闭环用于堵住两类静默缺陷：引用未实际读取的设计文档作为依据，以及 Product Design 声明页面模板覆盖但页面实际落到 Common Design。

结构化载体（顶层 `designContext`）：

路径占位声明：`common-design/...` 路径为 Common Design 的真实路径，可直接引用（页面模板固定在 `references/02-template/`，组件映射固定在 `references/05-components/`，组件形态使用判定固定在 `references/03-patterns/03-widget-patterns/`，目录级读取用 `common-design/references/03-patterns/03-widget-patterns/#*` 留索引痕迹，作为依据时必须精确到命中文件的小节锚点）；`product-design/...` 路径**本 Skill 一律不预置**——Product Design 的目录结构随产品而异，其文档路径与章节锚点必须取自当前实际加载的 Product Design Skill，示例中一律写作 `<product-design 文档路径>#<章节锚点>` 占位。引用路径与真实目录不一致时，`designReferences.ref` 既无法在 `readLedger` 锚点级命中（RULE-43 阻断），也无法供人工直达原文复核。

```json
"designContext": {
  "commonDesign": {"skillId": "common-design", "read": true},
  "productDesign": {
    "matched": true,
    "skillId": "<product-design-skill-id>",
    "coverage": [
      {"capability": "template", "relation": "override", "appliesTo": ["page-table-overview"]},
      {"capability": "filtering", "relation": "override", "appliesTo": ["page-table-overview"]},
      {"capability": "theme", "relation": "extend", "appliesTo": []}
    ],
    "capabilitySweep": [
      {"capability": "template", "decision": "hit", "reason": "覆盖概览页模板", "appliesTo": ["page-table-overview"]},
      {"capability": "filtering", "decision": "hit", "reason": "覆盖筛选区形态", "appliesTo": ["page-table-overview"], "evidenceRef": "<product-design 文档路径>#<章节锚点>"},
      {"capability": "theme", "decision": "not-hit", "reason": "本需求不涉及主题层"}
    ]
  },
  "readLedger": [
    {"ref": "common-design/references/02-template/01-page-types.md#page-table-overview", "status": "read"},
    {"ref": "<product-design 文档路径>#<章节锚点>", "status": "read"},
    {"ref": "<product-design 文档路径>#*", "status": "read"},
    {"ref": "product-design/SKILL.md#*", "status": "index-only"}
  ]
}
```

readLedger 采用**锚点粒度**：每条为 `{ "ref": "<文档路径>#<章节/模板条目>", "status": "read|index-only" }`；整篇已读用 `#*` 显式声明。

| 场景 | 级别 | errorCode |
|---|---|---|
| `designReferences` 中 `common-design` / `product-design` 来源的 `ref` 未在 `readLedger` 中**锚点级**命中（读了同文档的另一小节不算） | error | DESIGN_REF_UNREAD |
| 命中的 `readLedger` 条目状态为 `index-only`（仅读索引/摘要却作为依据） | error | DESIGN_REF_UNREAD |
| 该来源 `ref` 不是精确锚点（缺少 `#`） | warning | DESIGN_REF_UNANCHORED |
| Product Design 声明某能力（含模板）`extend` / `override` 且页面命中，但该页未登记同 `ability` 的 `source=product-design` 依据 | error | ABILITY_SOURCE_NOT_REGISTERED |
| Product Design 声明页面模板 override 且页面命中，但页面未直接采用 PD 页面模板（仍写 Common Design 模板 ID，或 `templateBase != product`、`productTemplateRef` 为空） | error | TEMPLATE_OVERRIDE_NOT_APPLIED |
| 采用 Product Design 页面模板（PD override 模板）但模板文档依据未在 readLedger 精读（status=read） | warning | PD_TEMPLATE_BASIS_UNREAD |
| 页面 `templateBase=product` 但未声明 `productTemplateRef`、或 `designContext` 未声明 `productDesign.matched=true`、或未登记 `source=product-design` 依据 | error | TEMPLATE_SOURCE_UNREGISTERED |
| `productDesign.matched=true` 但缺少 `skillId` | warning | DESIGN_CONTEXT_INCOMPLETE |

匹配规则：`readLedger.ref` 与 `designReferences.ref` 均归一化为 `<文档路径>#<锚点>`；命中要求**文档与锚点同时一致**且 `status=read`；`#*` 表示整篇已读（覆盖该文档任意锚点）。页面命中某能力时，`designReferences` 依据条目用 `ability` 字段标注对应能力。

能力范围不止模板：Product Design 对 `component`（组件映射/业务封装组件）或 `pattern`（交互模式，如筛选方式）等能力声明 `extend` / `override` 且页面命中时，页面必须登记同 `ability` 的 `source=product-design` 依据（否则 `ABILITY_SOURCE_NOT_REGISTERED`），且组件名不得一律退回 Common Design 通用组件；Pattern 层 `component_requirements` 结论须回填到页面 `componentContract.patternComponents`。

### 11.11 未核验实现细节隔离（RULE-44）

设计阶段（`partial` / `unavailable`）只做设计语义，不把未核验的实现细节当作已确认设计结论。`codeAvailability` 缺省时按 `unavailable` 处理（RULE-24 `CODE_STATUS_UNDECLARED` 提示），不再静默跳过。

| 场景 | 级别 | errorCode |
|---|---|---|
| 未声明 `codeAvailability`（按 unavailable 处理） | warning | CODE_STATUS_UNDECLARED |
| `partial` / `unavailable` 下 `codingGuide.pageItems[].target.path` 非空 | error | PATH_WITHOUT_VERIFY |
| `partial` / `unavailable` 下 `target.export`（真实导出名）非空 | error | EXPORT_WITHOUT_VERIFY |
| `partial` / `unavailable` 下字段 / 编码指导 / 复用映射出现未核验的产品专有组件名（非 `Ix` 标准组件） | error | COMPONENT_WITHOUT_VERIFY |
| `partial` / `unavailable` 下 `mappingRef` 为真实文件路径 | error | MAPPINGREF_WITHOUT_VERIFY |
| `partial` / `unavailable` 下 `visualBaselineRef` 指向真实可视化基线页面 | error | VISUAL_BASELINE_WITHOUT_VERIFY |
| `partial` / `unavailable` 下 `restoreRequirement.components[].path` 非空 | error | COMPONENT_PATH_WITHOUT_VERIFY |
| `partial` / `unavailable` 下业务组件名已被 Product Design 登记（`designReferences` 的 `source=product-design` 的 `ability` / `component` / `components`，或 `componentContract.patternComponents[].components`） | warning | COMPONENT_WITHOUT_VERIFY |

组件名判定：令牌以大写字母开头的驼峰 / 缩写名且包含 >= 2 个大写字母、且不以 `Ix` 开头（iDux 标准组件豁免）；字段表（`tableFields` / `formFields` / `filterFields` / `columns` 的 `iduxComponent` / `component`）、编码指导 `target.component` / `target.components`、复用映射 `restoreRequirement.components[].name` 均在扫描范围。

Product Design 已登记降级：当某组件令牌已被页面的 Product Design 依据登记（`codingGuide.designReferences` 中 `source=product-design` 条目的 `ability` / `component` / `components`，或 `componentContract.patternComponents[].components`）时，视为“PD 已登记但代码未核验”，级别由 error 降为 warning（errorCode 仍为 `COMPONENT_WITHOUT_VERIFY`），提示保留业务组件名并标注“待 Coding 阶段核验”，不得因此退回 iDux 通用组件。

设计意图与实现名的位置边界（RULE-44 的允许表达与禁止位置）：

| 位置 | 性质 | 是否允许写未核验的业务组件名 |
|---|---|---|
| `componentContract`（含 `patternComponents`）、`codingGuide.implementationNotes`、`codingGuide.designReferences`（用 `ability` 表达） | 设计意图 | 允许；须以语义级能力名表达并标注“待核验”，来源为 Product Design 时登记 `source=product-design` 与 `ability` |
| 字段级 `iduxComponent` / `component`、`codingGuide.pageItems[].target.component` / `target.components`、`restoreRequirement.components[].name`、`sections[].component` / `filterComponent` / `topComponent` | 实现名 | 禁止写未核验的业务组件真实名；须写 Ix 标准组件或语义级描述，真实导出名留待 Coding Gate |

替代写法：当 Product Design 已登记某业务封装组件、但当前代码状态为 `partial` / `unavailable` 时，不得因为无法核验就一律退回 iDux 通用组件；应在上述“设计意图”位置写“<Product Design 业务能力名>（待 Coding 阶段核验）”，并在 `designReferences` 登记 `source=product-design` + `ability`。

### 11.12 线框与区域结构双向一致性（RULE-37 / RULE-45 / RULE-46 / RULE-47）

结构校验除正向断言（RULE-09/10/11/12 要求必需区域存在、顺序正确、组件齐备）外，还需反向核对结构化 `regions`、底部按钮与 `wireframe.ascii` 实际绘制是否互相印证。

底部操作区按钮（RULE-37）：`wireframe.ascii` 底部操作区必须按模板 `footer.buttonOrder` 绘制按钮，且按钮文案落在模板允许的标签集合内。按钮文案与语义槽位的对应关系由校验器的槽位标签集合统一登记：`previous`（上一步/上一个）、`next-or-complete`（下一步/下一个/完成/提交）、`cancel`（取消）、`confirm`（确定/确认/保存）、`close`（关闭）；详情抽屉（detail-drawer）与日志详情抽屉（log-detail-drawer）按 Common Design 已取消底部关闭按钮——关闭入口统一使用抽屉右上角 X，线框图与 footerActions 不得再画"关闭"，抽屉类页面底部按钮统一左对齐（left），弹窗类页面保持右对齐（right）。

| 场景 | 级别 | errorCode |
|---|---|---|
| 底部操作区一个模板按钮都没画（如仅画"关闭"） | error | FOOTER_ASCII_BUTTON_MISSING |
| 底部按钮出现顺序与模板 buttonOrder 不一致 | error | FOOTER_ASCII_ORDER_MISMATCH |
| 底部按钮文案不在模板允许集合（缺次要按钮在顺序正确时降为 warning） | error / warning | FOOTER_ASCII_BUTTON_MISSING |
| 底部操作区出现模板外的业务自定义按钮（如"保存并关闭"）且未声明 override | error | FOOTER_ASCII_CUSTOM_BUTTON |
| 模板声明底部按钮对齐（`footer.alignment`）为 right，ascii 底部按钮画在左侧；或声明 left 却画在右侧（不可靠判定场景静默跳过，见 11.25） | error | FOOTER_ASCII_ALIGNMENT_MISMATCH |
| `regions[].position` 的相对顺序与 `wireframe.ascii` 中区域标签首次出现的行序不一致 | warning | WIREFRAME_REGION_ORDER_MISMATCH |
| 页面级单例控件（导出/导入/刷新/查询/重置/确定/取消等，见校验器 `SINGULAR_CONTROLS`）在 `wireframe.ascii` 中同页重复绘制 | warning | WIREFRAME_DUPLICATE_CONTROL |
| 同一内容区域（步骤条/Tab/工具栏/筛选区/分页，见校验器 `REGION_SINGLETON_KEYS`）在 `wireframe.ascii` 中被重复绘制 | warning | WIREFRAME_DUPLICATE_REGION |
| 页面筛选声明为高级搜索（IxProSearch/高级搜索，见校验器 `PROSEARCH_MARKERS`）时，`wireframe.ascii` 仍单独绘制筛选区/查询区/过滤区行（平铺筛选项）；例外：页面或筛选区区块声明 `filterMode: "mixed"`（日期时间范围筛选组件 + 高级搜索组件并存）时，独立的日期时间范围筛选行合法放行，其余平铺行仍告警 | warning | WIREFRAME_PROSEARCH_FILTER_DUPLICATE |
| `wireframe.ascii` 内容行右边界（右竖线）错位，疑似两列结构断裂 | warning | WIREFRAME_COLUMN_ALIGNMENT |

**业务自定义底部按钮**：底部操作区允许出现模板 buttonOrder 之外的业务按钮（以业务为准），但必须通过 `templateContract.override` 声明覆盖来源；未声明即被 RULE-37 判为 `FOOTER_ASCII_CUSTOM_BUTTON` 阻断。

**模板 override 对结构校验的影响**：页面 `templateContract.override.enabled = true` 时，RULE-09/10（必需区域）、RULE-11（区域顺序）、RULE-12（必需组件）、RULE-14（表格语义）对该页自动放宽（校验器跳过对应结构断言），结构以 `templateContract.override.source` 声明的 Product Design 页面模板定义为准；RULE-20（footer 对齐）与 RULE-37（底部按钮文案/自定义按钮）本就读 override。放宽后仍须保留 `override.source` 登记，不得省略。

### 11.13 下拉选项完整性与维度保留（RULE-48）

固定选项型下拉（表单下拉、筛选下拉，以及单选/多选等枚举控件）在设计说明书中必须**逐项完整列出全部选项**，禁止用“等 / 例如 / 如：/ …”只举例，否则 Coding 阶段会照抄示例、漏掉未列出的选项。校验器对“选项/规则”（表单 `rules`）与“选项范围”（筛选 `options`）单元格做完整性校验，**列全优先于规则**：选项单元格应先列出完整选项，再补充其它规则/校验说明。除**选项值完整性**外，需求源枚举表含**分组/层级列**时还必须保留**维度**：值齐但维度被压平成单层列表，同样会导致 Coding 出不了分组/树形下拉，属本条规则职责。

**声明约定**：页面对象增加 `requirementOptionSets`，逐字段声明需求文档给出的完整选项集（与 `requirementFieldNames` 同为“声明—校验”闭环）：

```json
"requirementOptionSets": [
  {"field": "风险等级", "options": ["高", "中", "低"]},
  {"field": "处置状态", "options": ["待处置", "处置中", "已处置", "已忽略"], "source": "requirement"},
  {"field": "生效范围", "dimension": "group", "sourceColumns": ["终端组", "终端"],
   "options": ["全部终端", "终端组A", "终端1", "终端组B", "终端2"]}
]
```

- `field`：字段名（对应字段数组中的 `name`，支持精确或双向包含匹配）。
- `options`：需求文档要求的完整选项列表（数组；也兼容以 `/`、`、`、`,`、`;` 等分隔的字符串）。
- `source`：可选，选项来源标记（requirement / product-design / common-design / code / ai-fill）。
- `dimension`：可选，需求源枚举表的维度标记，取值 `flat`（默认，单层）/ `group`（分组）/ `hierarchy`（层级/树/级联）；也可直接写中文“分组 / 层级”。
- `sourceColumns`：可选，需求源枚举表的列名数组（如 `["终端组", "终端"]`）；声明 ≥2 列即视为 `group`（源表“分组列 + 值列”结构）。仅当 `dimension=group/hierarchy` 或 `sourceColumns` ≥2 列时才启用维度校验，缺省 `flat` 零负担。

**校验项**（条件式：页面声明 `requirementOptionSets` 时启用）：

| 场景 | 级别 | errorCode |
|---|---|---|
| 声明选项未全部出现在该字段表单 `rules` 或筛选 `options` 单元格 | error | REQUIRED_OPTION_MISSING |
| 声明选项集的字段未出现在页面任何字段数组 | error | OPTION_FIELD_NOT_FOUND |
| 选择类字段（component/iduxComponent 命中下拉/select/单选/多选等）选项单元格出现 等/例如/如：/… 截断指纹（未声明选项集） | warning | OPTION_TRUNCATION_MARKER |
| 选项集声明项非对象（{field, options}） | warning | OPTION_SET_INVALID |
| 选项集声明缺少 field 或 options | warning | OPTION_SET_INCOMPLETE |
| 声明了 `dimension=group/hierarchy`（或 `sourceColumns` ≥2 列）但选项单元格被压成单层列表，未保留分组/层级维度 | warning | OPTION_DIMENSION_LOST |

**维度保留的口径分工**（避免两处口径漂移）：
- **是否保留维度**属于本条规则（需求事实保全）：分组写成“组名：选项A/选项B/…”，层级写成“父级 → 子级”，或用分组标签/缩进表达；禁止压平为单层列表。
- **用什么控件承载该维度**（分组下拉、树形下拉、带搜索的树等）**不在本条规则判定**，按 RULE-54 由 Common Design widget patterns（`03-patterns/03-widget-patterns/`）判定，并把命中的判定小节锚点登记到 `codingGuide.designReferences` 且 `readLedger` 命中 `status=read`（缺依据或未精读由 RULE-54 告警）。

**选项令牌匹配**：校验按选项分隔符（`/`、`、`、`,`、`;`、换行等）拆分单元格，去掉标签前缀（如“选项：”）、括号补充（如“（默认）”）与尾部截断标记（如“低等”的“等”）后逐项归一比对，避免“指定终端”被“指定终端组”这类前缀误判。

**示例**：声明 `{"field": "生效范围", "options": ["全部终端", "指定终端组", "指定终端"]}`，但筛选字段 `options` 只写 `全部终端/指定终端组`，则 RULE-48 以 `REQUIRED_OPTION_MISSING` 阻断并指出缺失选项 `指定终端`；写成 `全部终端/指定终端组/自定义等`（未声明选项集）则触发 `OPTION_TRUNCATION_MARKER` 告警。声明 `{"field": "生效范围", "dimension": "group", "options": ["终端组A", "终端1", "终端2"]}` 但选项单元格只写 `终端组A/终端1/终端2`（压平）则触发 `OPTION_DIMENSION_LOST` 告警；写成 `终端组A：终端1/终端2` 保留维度则不告警。

### 11.14 详情页字段去重（RULE-49）

详情类页面（详情抽屉 / 下钻详情页 / 详情弹窗）顶部常有“对象摘要 / 详情概览卡片”，已展示名称、状态等关键字段；Common Design 明确这些字段不应在下方“详情描述列表”中重复展示。本校验作为兜底，避免同一字段（如启用状态）在概览卡片、基本信息描述列表等多处以不同形态重复出现。

**区域定义**：
- Zone A（概览卡片 / 对象摘要字段）：页面声明的 `detailSummaryFields` 优先；未声明时取页面级/区块 `cardFields`，以及摘要卡片型区块（`type`/`title` 命中 summary-card/object-summary/summary/profile/对象摘要/摘要卡片/摘要/概览卡片）的 `fields`/`detailFields`。注意 overview/概览 属概览内容列表，归 Zone B。
- Zone B（详情描述列表字段）：区块 `type`/`title` 命中描述列表型（overview/descriptions/description/detail/detail-content/basic-info/概览/描述列表/描述/详情/基本信息/详情信息/概要）的 `fields`/`detailFields`/`cardFields`，以及页面级 `detailFields`。

**声明约定（推荐，与 RULE-36/48 同为“声明—校验”闭环）**：页面对象增加 `detailSummaryFields`，显式声明概览卡片/对象摘要已展示的字段名数组；未声明时回退为 `cardFields` + 摘要型区块的启发式判定。

```json
"type": "详情抽屉",
"detailSummaryFields": ["策略名称", "启用状态"],
"detailDedupExempt": {"启用状态": "概览用徽标、详情需可编辑，属有意重复"}
```

**校验项**（条件式：仅详情类页面，且同时存在概览卡片/摘要字段与描述列表字段时启用）：

| 场景 | 级别 | errorCode |
|---|---|---|
| 概览卡片/对象摘要已展示字段又在详情描述列表重复出现 | warning | DETAIL_FIELD_DUPLICATE |
| 同一详情描述列表区块内字段名重复出现 | error | DETAIL_FIELD_DUPLICATED_IN_LIST |

**豁免与排除**：`excludedFields` 与页面级 `detailDedupExempt`（字段名到原因的映射，或字段名数组）中的字段不参与去重；历史/日志/记录/时间线类区块（history/timeline/audit/操作记录/变更记录/历史/日志/审计/时间线）与 `tableFields` 不参与，避免把“状态变更记录表”误判为重复。

**与 RULE-36 的关系**：概览卡片字段只需落在 Zone A（`cardFields`/摘要区块/`detailSummaryFields` 对应字段）即满足 RULE-36 字段完整性（RULE-36 统计任意字段数组），**去重不违反完整性**，无需为“防漏”而在描述列表重复。

**示例**：详情抽屉 `cardFields` 为 `[策略名称, 启用状态]`，基本信息描述列表 `detailFields` 又含 `策略名称`，则触发 `DETAIL_FIELD_DUPLICATE`；若确有需要（如状态既做概览徽标又需可编辑），写入 `detailDedupExempt` 即不再告警。

### 11.15 按钮/可点击操作表（RULE-50）

每个区块的"按钮/可点击操作"以**表格**输出，列顺序固定为：**操作 | 触发方式 | 使用组件 | 文案或字段 | Demo反馈 | 来源**。没有二次确认的操作直接写明交互行为；涉及二次确认或"局部面板"（小到不足以单独画线框图）的操作，必须在同一行写清**用什么组件**以及**对应文案或字段**。

**行字段定义**（区块 `actions` 数组元素，兼容旧的字符串写法）：

| 键 | 含义 | 必填场景 |
|---|---|---|
| `name` | 操作名称（删除/禁用/移动…） | 必填 |
| `trigger` | 触发方式/确认方式（直接生效、标准确认弹窗、弹窗+管理员密码、局部面板、打开弹窗/抽屉…） | 涉及确认/面板时必填 |
| `component` | 使用组件（确认弹窗、面板、具体组件名） | 涉及二次确认/局部面板时必填 |
| `text` | 文案（确认标题+正文，可多行，整句写法） | 高影响操作必填（与 confirmMessage 二选一） |
| `confirmMessage` | 二次确认提示两段式结构：`primary`（主信息，触发动作的核心问句，**必填**）+ `secondary`（辅助信息，后果说明与操作提醒，选填）。结构对应 Common Design 提示组件的主辅信息展示契约，具体文案与结构真值以已读取的 CD 提示组件规范为准、本 Skill 不决定文案；HTML 渲染为「主信息：…／辅助信息：…」分行区分展示 | 高影响操作推荐（与 text 二选一） |
| `fields` | 面板/弹窗内的字段或组件（数组或文本，如"选择框 + 之前/之后 下拉框"） | 面板/弹窗含表单时填 |
| `feedback` | Demo 反馈/点击结果（删除后从列表移除、状态变为已禁用…） | 建议填写 |
| `impact` | 影响级别（`high`/`normal`），缺省自动识别 | 可选 |
| `confirm` | 是否二次确认（布尔），缺省按触发方式识别 | 可选 |
| `source` | 组件与文案的设计来源：`product-design` / `common-design` / `requirement` / `code` / `ai-fill` | 提供组件或文案时必填 |
| `sourceRef` | 来源可定位引用（`<文档路径>#<章节/模板条目>`） | `source` 为 product-design / common-design 时必填 |

**高影响操作的识别（自动识别 + 可配置）**：

- 自动识别：`impact: high` 或 `confirm: true`；`name` 命中默认高影响操作名或关键词即视为高影响。默认名：删除、禁用、重启、业务下线、批量处置、未保存离开；默认关键词：删除、禁用、停用、重启、下线、批量处置、批量删除、批量禁用、未保存、离开、移除、注销、清空、覆盖、解绑、提权、强制、处置、销毁、报废、重置。上述仅为示例基线。
- 可配置：spec 顶层或页面级 `actionRules` 可扩展/豁免（均为扩展语义）——`highImpactActions` 追加高影响操作名；`highImpactKeywords` 追加高影响关键词；`exempt` 指定跳过高影响校验的操作名（仍应人工确认）。

**组件与文案来源（硬约束）**：组件与文案**不得由 AI 自拟**，必须优先从 Product Design、其次从 Common Design 的 pattern 中查找；同一能力两者都定义时**以 Product Design 为准**。因此每个提供组件/文案的行都必须标注 `source`，设计库来源还须给出 `sourceRef` 锚点。

**校验项（error 阻断 / warning 提示）**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 高影响操作缺少二次确认文案（text 整句与 confirmMessage.primary 均为空） | error | ACTION_CONFIRM_TEXT_MISSING |
| 声明了 confirmMessage 结构但 primary（主信息）为空 | error | INVALID_CONFIRM_MESSAGE |
| 操作涉及二次确认/局部面板但未写明使用组件 | warning | ACTION_COMPONENT_MISSING |
| 声明了弹窗/面板组件但既无文案也未列字段（text/fields/confirmMessage 均空） | warning | ACTION_CONTENT_MISSING |
| 组件/文案来源缺失、标为 ai-fill、缺锚点或取值非法 | warning | ACTION_SOURCE_NOT_TRACED |
| 操作行缺少操作名称 | warning | ACTION_NAME_MISSING |

**兼容**：`actions` 仍可写字符串列表（如"查询：按条件刷新表格"），此类旧写法按单列渲染、不参与 RULE-50 校验。

**示例 A：高影响操作表**

| 操作 | 触发方式 | 使用组件 | 文案或字段 | Demo反馈 | 来源 |
|---|---|---|---|---|---|
| 删除 | 标准确认弹窗 | IxModal.confirm | 主信息：确认删除已选的 PE 吗？<br>辅助信息：删除后，数据不可恢复，请谨慎操作。 | 删除成功后从列表移除 | common-design#modal |
| 禁用 | 标准确认弹窗 | IxModal.confirm | 主信息：确认禁用吗？<br>辅助信息：禁用后，相关业务可能受影响，请谨慎操作。 | 状态变为已禁用 | common-design#modal |
| 业务下线 | 弹窗 + 管理员密码 | 确认弹窗 + 密码输入 | 主信息：确认下线吗？<br>辅助信息：下线后，业务访问可能受到影响，请谨慎操作。 | 状态变为已下线或下线中 | product-design#<锚点> |
| 批量处置 | 标准确认弹窗 | IxModal.confirm | 主信息：确认执行批量处置吗？<br>辅助信息：将对选中的对象执行批量操作，请谨慎操作。 | 批量更新状态或提示部分成功 | common-design#modal |
| 未保存离开 | 标准确认弹窗 | IxModal.confirm | 主信息：确认离开吗？<br>辅助信息：当前修改未保存，离开后不会生效，请谨慎操作。 | 保存、放弃、继续编辑 | common-design#modal |

对应 JSON 写法（推荐 confirmMessage 两段式，`content` 列由渲染器自动分行展示）：

```json
{
  "name": "删除", "trigger": "标准确认弹窗", "component": "IxModal.confirm",
  "confirmMessage": { "primary": "确认删除已选的 PE 吗？", "secondary": "删除后，数据不可恢复，请谨慎操作。" },
  "feedback": "删除成功后从列表移除",
  "source": "common-design", "sourceRef": "common-design/references/05-components/idux-component-map.md#modal"
}
```

旧写法（text 整句）仍合法：`"text": "确认删除吗？\n删除后，数据不可恢复，请谨慎操作。"`——HTML 单元格按换行分行显示，但主/辅信息不分离；带二次确认提示的操作优先用 confirmMessage 结构。

**示例 B：局部面板 + 二级弹窗（移动）**

| 操作 | 触发方式 | 使用组件 | 文案或字段 | Demo反馈 | 来源 |
|---|---|---|---|---|---|
| 移动 | 局部面板（置顶直接生效；指定位置再出弹窗） | 下拉面板 + 确认弹窗 | 字段：目标类型选择框、之前/之后 下拉框；文案：确认移动到指定位置吗？ | 置顶即时生效；指定位置确认后插入到目标项前后 | product-design#<锚点> |

### 11.16 表格区按钮位置（RULE-51）

表格区所有按钮（**批量操作**，以及**其他子功能入口按钮**，如新增/导入/导出/刷新等）必须**统一绘制在表格区左上角工具栏**，禁止绘制在表格框下方或其他区域。

**列设置为表格组件自带功能，线框图不得绘制**：列设置/列配置是表格组件（IxTable）自带能力，不是页面按钮；线框图与按钮说明均不得将其画为独立按钮（画在工具栏或表格下方均会被校验器告警）。同理，分页、排序等组件自带能力也不单独绘制。

**判定逻辑（warning）**：
- 定位 ascii 线框图中的表格框：取"内部含 `|` 分隔数据行"的最小嵌套盒子，记录其上/下边界行号。
- `TABLE_BUTTON_MISPLACED`：表格关联按钮关键词（批量/导入/导出/刷新/更多/排序/置顶/移动/新增/新建/设置/删除/编辑/停用/启用）出现在表格框**下边界之下**的行（分页行、底部操作区行、纯边框行、列设置行除外）。
- `TABLE_ACTION_NOT_IN_TOOLBAR`：`批量`类按钮出现在表格工具栏区域之外（工具栏区域 = 紧邻表格框上方一行至表格框内部）。
- `WIREFRAME_COLUMN_SETTING_DRAWN`：ascii 任意行出现"列设置/列配置"字样（画在工具栏、表格下方均告警）。
- 表格页判定为"含 `|` 分隔数据行的嵌套盒子"；无表格框的 ascii（弹窗/表单等）自动跳过。

**校验项（warning 提示）**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 表格关联按钮绘制在表格框下方 | warning | TABLE_BUTTON_MISPLACED |
| 批量操作按钮未置于表格区左上角工具栏 | warning | TABLE_ACTION_NOT_IN_TOOLBAR |
| 列设置绘制为独立按钮（表格组件自带功能，不得绘制） | warning | WIREFRAME_COLUMN_SETTING_DRAWN |

**示例（错误）**：

```
│ ┌──────────────┐ │
│ │ 名称 | 状态   │ │
│ └──────────────┘ │
│ [批量操作] [新增] │   <- 错误：表格按钮绘制在表格框下方
```

**示例（正确）**：

```
│ [批量操作] [新增] │   <- 正确：表格按钮置于表格区左上角工具栏
│ ┌──────────────┐ │
│ │ 名称 | 状态   │ │
│ └──────────────┘ │
```

### 11.17 需求入口落位闭环（RULE-52）

防止 PRD 明确点名的入口位置在页面拆解与线框图绘制中被静默丢失。典型场景：除对象管理页自身的"新增"按钮外，还要在另一个既有页面（如安全事件页告警列表行内操作）加入口，打开同一个配置容器，结果入口未落位、编码漏做。

**前置声明（条件式）**：只要 PRD 点名入口，就必须在 demo-spec 顶层声明 `requirementEntryPoints`（每个入口挂载点一条），范围外宿主另在顶层 `entryHosts` 登记；未声明 `requirementEntryPoints` 时本规则不启用，不产生任何校验项。字段定义见 references/01-workflow/01-output-templates.md 第 4.3 节。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 入口挂载点缺少 host/hostScope/location/trigger/container，或 hostScope 非法 | error | ENTRY_POINT_INCOMPLETE |
| in-scope 宿主页面不存在于 `pages`，或宿主页面的 `sections` 操作 / `operations` 中未出现该触发元素与打开容器 | error | ENTRY_POINT_NOT_PLACED |
| out-of-scope 宿主未在 `entryHosts` 登记、未完成 Tier1 精读、或缺对应开发项、或开发项悬空 | error | ENTRY_HOST_UNREGISTERED |
| out-of-scope 宿主落位说明（`entryHosts[].wireframe`）缺失或为空 | warning | ENTRY_NOT_DRAWN |
| out-of-scope 宿主落位说明未写清入口在宿主内的位置与触发元素 | warning | ENTRY_NOT_DRAWN |

**落位判定**：

- 入口落位与绘制口径：
  - in-scope：宿主页面 `sections` 的 `actions` 行、或页面 `operations`（`open-container` 的 `targetPageId`）、或页面 JSON 文本中出现该入口的 `trigger` / `container` 之一，即视为已落位；同时须在宿主页面（本来就要绘制的）线框 ascii 中标注入口标记（`trigger`、`container` 或"入口"字样），缺失即 ENTRY_NOT_DRAWN。
  - out-of-scope：`entryHosts` 中以 `id`/`name` 命中宿主，且满足 `read=true` 或 `readTier=tier1`，且 `devItem` 非空并能在任一页面 `codingGuide.pageItems` 中找到，即视为已闭环；缺任一项即 ENTRY_HOST_UNREGISTERED。
  - out-of-scope 落位说明：`entryHosts[].wireframe` 写一行宿主落位说明（宿主内位置 + 触发元素 + 打开容器 + 编码要求），**不再要求绘制宿主完整线框图**；说明为空，或既不含 `trigger` 文本、也不含任何位置关键词（位置/操作列/工具栏/按钮/页头/行内/菜单/标签页/栏/列/入口等），即 ENTRY_NOT_DRAWN。

**示例（合法）**：

```json
{
  "requirementEntryPoints": [
    {"id": "EP01", "host": "P002", "hostScope": "in-scope", "location": "白名单列表工具栏",
     "trigger": "新增", "container": "P003", "source": "PRD F1"},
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

其中 `P003-E01` 必须存在于打开容器页面（P003）的 `codingGuide.pageItems`（`scope` 建议 `entry-point`）。

**示例（错误）**：PRD 点名"告警列表加入行为白名单"，但只声明了对象管理页自身的"新增"入口，PRD 点名的告警列表入口未出现在 `requirementEntryPoints`，或出现在其中但宿主未登记、落位说明为空或未写清位置与触发元素 -> 触发 ENTRY_POINT_NOT_PLACED / ENTRY_HOST_UNREGISTERED / ENTRY_NOT_DRAWN。

### 11.18 页面定位证据闭环（RULE-53）

防止"定位宿主页面/复用页面时按文件名近似匹配"导致的张冠李戴。典型场景：应在"安全事件 → 事件详情 → 告警列表"Tab 加入口，AI 读到名为 `alert-list` 的文件就据此判定入口位置，而 `alert-list` 实为"告警链"页面，"告警列表"是 `alarm-list`，于是入口落到了错误的页面语义上。

**前置声明（条件式）**：声明 `requirementEntryPoints`（其中 `out-of-scope` 宿主）或顶层 `pageIdentityRefs` 时本规则启用；`in-scope` 宿主仅在显式提供 `hostEvidence` 时校验。字段定义见 references/01-workflow/01-output-templates.md 第 4.4 节。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 缺身份证据或证据不全（`navPath` 空；代码模式缺 `route`/`codeRefs`；退化模式缺 `title` 与 `tabs`） | error | HOST_IDENTITY_UNVERIFIED |
| `matchedBy` 含文件名/目录名（filename/dir/path 等），或不含任何强锚点 | error | HOST_IDENTITY_FILENAME_ONLY |
| 存在多个形近/近义候选（`candidates` > 1）但未记录排除理由（`rejected` 为空） | warning | HOST_IDENTITY_AMBIGUOUS |
| 代码导航路径末级与 PRD 声明路径末级对不上 | error | HOST_NAVPATH_MISMATCH |

**判定要点**：

- 强锚点：`route` / `menu` / `tab` / `title` / `component` 等；文件名类（`filename`/`file`/`dir`/`path` 等）一律不作为定位依据。
- 退化模式（`identitySource: "degraded"`）：环境无代码或不完整时，以 `title`（标题/组件导出名）+ `tabs`/`navPath`（侧边栏/Tab 文案）对证，允许缺 `route`/`codeRefs`。
- 路径对证：`hostEvidence.prdNavPath` 与 `hostEvidence.navPath` 的末级须语义一致（如均为"告警列表"），否则判为疑似的张冠李戴。

**示例（合法 / 错误）**：合法证据见 11.17 示例中 EP02 的 `hostEvidence`；错误示例——`matchedBy: ["filename"]` 触发 HOST_IDENTITY_FILENAME_ONLY；`navPath` 末级为"告警链"而 `prdNavPath` 末级为"告警列表"触发 HOST_NAVPATH_MISMATCH。

### 11.19 组件形态描述（RULE-54）

防止"表格/表单字段只写组件名、未说明选用哪种形态"导致 Coding 还原不出正确外观。典型场景：`IxTag` 有多种标签样式，`IxSelect` 下拉面板按选项数量/层级有多种形态（带搜索框/支持新增/用树组件/需分组），单选/多选控件有多种形态（radio/卡片/下拉）。

**前置声明（条件式）**：字段声明了 >1 个形态候选 `formCandidates` 时本规则启用；仅一个候选或未声明的字段不校验（单形态组件零负担）。

**取值口径（两层来源，各管一段）**：
- 命名/枚举真值：形态清单与命名以已读取的 Common Design 组件映射（`common-design/references/05-components/idux-component-map.md`，按组件锚点精读）为准，本 Skill 不内置形态目录；命中匹配的 Product Design 已登记业务封装时以 Product Design 为准。
- 选择依据真值：本页该选哪一种形态，以 Common Design widget patterns（`common-design/references/03-patterns/03-widget-patterns/`）为判定依据，按"目录级索引 `#*` 定位命中控件对应文件 + 精读其判定小节"读取（避免整目录通读）；Product Design 侧 pattern 文档同等可用。
- 两层依据都必须锚点级登记到页面 `codingGuide.designReferences` 且 `readLedger` 命中 `status=read`；`index-only` 视为未读（RULE-43 阻断）。只写形态不读依据、或读了依据不登记，都会被告警。

**两段式写法（形态 + 增强项）**：Common Design 推荐的写法常为"形态主值 + 增强项"（如 `级联（可搜索）`、`平铺+搜索`、`深色标签（支持新增）`）。`iduxComponentForm` 按最长候选子串匹配形态主值，主值在 `formCandidates` 内即视为合法；增强项是 Common Design 组件能力的一部分，不构成"未知形态"。`formCandidates` 仍只登记纯形态主值。

**判定结论留痕（`formDecision`）**：读了判定小节就必须把结论写下来——声明多形态候选且已选形态的字段，须在字段上补一句话判定结论 `formDecision`（引用判定小节锚点依据并**包含所选形态名**；如按 PRD 明确要求偏离判定链，须在结论中写明来源）。判定结论与所选形态对不上 = 判定链没被执行，倒逼生成时真正走判定链。

**变体编号落位（`iduxComponentVariantId`，条件必填）**：Common Design 组件映射表登记了变体编号的形态（已核实示例：IxTag 深色标签 -> `IxTag_Filled`；其余形态是否登记编号以映射表实际内容为准），字段必须填写 `iduxComponentVariantId`；映射表未登记编号的形态留空，并在 `formDecision` 末尾写明"该形态无变体编号登记"——让"查过没有"与"漏查"可区分。装配字段时禁止只写形态名就收工：**形态判定链的产出物是"形态名 + 变体编号"一对**，只写形态名等于判定链没走完。**防伪约束**：本 Skill 文档与示例中出现的编号仅 `IxTag_Filled` 为真实登记示例，任何其他编号字样（包括早期版本遗留写法）均为示意占位，**禁止从本文档复制编号到字段**——真实编号必须逐字段回查 Common Design 组件映射表；自洽的虚构编号会绕过全部校验（填了编号、判定说明也引用它），只有映射表是真值源。**声明轨兜底**：组件映射表读取后按本页用到的组件登记 `componentVariantCoverage` 覆盖声明，触发存在性对账、堵住"没查编号→静默遗漏"，详见 11.40。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 字段声明了多个形态候选 `formCandidates` 但未写 `iduxComponentForm` | warning | COMPONENT_FORM_MISSING |
| `iduxComponentForm` 主值（两段式按最长候选子串匹配）不在 `formCandidates` 内 | warning | COMPONENT_FORM_UNKNOWN |
| 已选形态但未写 `formDecision` 判定结论（判定链读了未留痕） | warning | FORM_DECISION_MISSING |
| `formDecision` 未引用所选形态名（结论与选择对不上） | warning | FORM_DECISION_MISMATCH |
| 声明了多形态候选，但页面未登记 Common Design 组件映射依据（或依据未精读命中） | warning | COMPONENT_FORM_SOURCE_UNREAD |
| 声明了多形态候选，但未登记 widget patterns 形态选择依据（或依据未精读命中） | warning | COMPONENT_FORM_RULE_UNREAD |
| 字段声明了样式变体编号 `iduxComponentVariantId`（Common Design 组件表登记的变体编号，如 IxTag 深色标签 -> `IxTag_Filled`）但未写 `iduxComponentForm` 形态名——编号必须与形态名成对出现 | warning | COMPONENT_VARIANT_WITHOUT_FORM |
| 判定说明（formDecision）中已出现本组件前缀的编号 token（如 IxTag_Filled）但字段 `iduxComponentVariantId` 未填——编号已在判定链中产生却未落到字段 | warning | COMPONENT_VARIANT_MISSING |
| `iduxComponentVariantId` 与判定说明中引用的编号不一致——编号与判定结论脱节，编码侧将引用错误变体 | warning | COMPONENT_VARIANT_MISMATCH |

**展示**：`iduxComponentForm` 并入既有"iDux组件名称"列展示（形如 `IxTag（深色标签）`），不新增列；由生成器 `scripts/generate_demo_spec_html.py` 的 `normalize_component_rows` 拼接。Common Design / Product Design 组件映射表登记了**样式变体编号**时，字段补填 `iduxComponentVariantId`（如 `IxTag_Filled`），HTML 与 Markdown 在"iDux组件名称"列右侧以独立**"组件编号"列**展示（有编号的单独写在编号列，映射表未登记编号的不写、留空，展示为 `IxTag（深色标签）` + 编号列 `IxTag_Filled`）——形态中文名括号保留可读性，编号独立成列供 Coding 直接引用；编号信息一律取自 Common Design / Product Design 组件映射表登记内容，**本 Skill 禁止自行编造编号、只做好信息展示**，无编号留空即为映射表未登记的正确表达。生成器 stdout 输出 `variantCoverage`（declared/filled/missing/coverage），HTML 生成后必须查看该指标——coverage 非满且无"无编号登记"说明时，逐字段回查映射表补编号，**不得以校验器 0 error 作为组件映射完整的证明**。

**示例**：

```json
[
  {"name": "风险等级", "display": "单标签", "iduxComponent": "IxTag", "iduxComponentForm": "深色标签", "iduxComponentVariantId": "IxTag_Filled", "formDecision": "按 Common Design 标签样式判定小节，风险等级语义醒目采用深色标签", "formCandidates": ["深色标签", "描边标签", "状态标签"], "description": "高/中/低，使用红/橙/蓝标签"},
  {"name": "办公地址", "component": "级联选择", "iduxComponent": "IxCascader", "iduxComponentForm": "级联（可搜索）", "formDecision": "省市区为固定三级层级，按 widget patterns 判定小节采用级联形态（含搜索增强）", "formCandidates": ["平铺", "级联"], "required": "是", "rules": "省/市/区三级联动"},
  {"name": "身份标签", "component": "可编辑标签", "iduxComponent": "IxTag", "iduxComponentForm": "深色标签（支持新增）", "formDecision": "按标签样式判定小节采用深色标签，PRD 要求运维可现场补充标签，保留 Common Design 新增增强项", "formCandidates": ["深色标签", "描边标签"], "description": "主机身份标记，支持新增"},
  {"name": "触发方式", "component": "单选卡片", "iduxComponent": "IxRadioGroup", "iduxComponentForm": "卡片形态", "formDecision": "选项仅两项且 PRD 要求平铺可见，按判定小节采用卡片形态", "formCandidates": ["基础 radio 形态", "卡片形态"], "required": "是", "rules": "自动/手动", "tips": ""}
]
```

**依据登记示例（两层依据 + 精读留痕）**（widget pattern 的具体文件名以 Common Design 实际目录为准，示例仅为占位；Product Design 侧同理写作 `<product-design 文档路径>#<章节锚点>`）：

```json
"codingGuide": {
  "designReferences": [
    {"source": "common-design", "ref": "common-design/references/05-components/idux-component-map.md#IxSelect"},
    {"source": "common-design", "ref": "common-design/references/03-patterns/03-widget-patterns/select-pattern.md#下拉面板形态选择"}
  ]
},
"designContext": {
  "readLedger": [
    {"ref": "common-design/references/05-components/idux-component-map.md#IxSelect", "status": "read"},
    {"ref": "common-design/references/03-patterns/03-widget-patterns/#*", "status": "index-only"},
    {"ref": "common-design/references/03-patterns/03-widget-patterns/select-pattern.md#下拉面板形态选择", "status": "read"}
  ]
}
```

错误示例：声明 `formCandidates: ["深色标签", "描边标签"]` 却未写 `iduxComponentForm` → COMPONENT_FORM_MISSING（warning）；写 `iduxComponentForm: "彩色卡片"`（主值不在候选内）→ COMPONENT_FORM_UNKNOWN（warning）；候选含 `级联` 却写 `iduxComponentForm: "平铺"` 且 `formDecision` 写级联结论 → FORM_DECISION_MISMATCH（warning，须核对判定小节后统一）。

### 11.20 能力发现完整性（RULE-55）

针对"Product Design 未读完就输出设计说明书"导致的典型漏读（该用 Product Design 业务组件的用成了 Common Design）：以**匹配到的 Product Design 自身声明的 `coverage`** 为真值，要求对其声明的**每一项能力**都显式判定"命中 / 未命中"，避免静默遗漏；判定为命中的能力必须已精读。

**前置声明（条件式）**：`designContext.productDesign.matched=true` 且 `coverage` 非空时本规则启用。

**结构化载体（`designContext.productDesign.capabilitySweep`）**：每项 `{ "capability": <能力名>, "decision": "hit|not-hit", "reason": <判定理由>, "appliesTo": [...], "evidenceRef": "<product-design 文档路径>#<章节锚点>" }`。

**取值口径**：能力清单来源于**当前实际加载的 Product Design**（其 Coverage / 能力声明）；本 Skill 不预置任何产品能力表或产品文档路径。控件特征（如资产/资产组选择、启禁用、数字范围、资产信息等）仅作为判定时的**辅助信号**，用于触发"是否需要复核该能力"，具体命中与否以 Product Design 声明为准。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| `coverage` 声明的某项能力在 `capabilitySweep` 中缺失，或判定非法（非 hit/not-hit） | warning | ABILITY_NOT_SWEPT |
| `capabilitySweep` 判定为 hit 的能力缺少 `evidenceRef`，或其 `evidenceRef` 未在 `readLedger` 中锚点级命中 `status=read` | warning | ABILITY_HIT_NOT_READ |

**示例**：

```json
"productDesign": {
  "matched": true,
  "skillId": "<product-design-skill-id>",
  "coverage": [
    {"capability": "component", "relation": "override", "appliesTo": ["page-table-basic"]}
  ],
  "capabilitySweep": [
    {"capability": "component", "decision": "hit", "reason": "启用资产信息业务封装组件", "appliesTo": ["page-table-basic"], "evidenceRef": "<product-design 文档路径>#资产信息"}
  ]
}
```

错误示例：`coverage` 声明能力 `component` 却无对应 `capabilitySweep` 项 → ABILITY_NOT_SWEPT（warning）；`capabilitySweep` 判定 hit 但 `evidenceRef` 指向未精读锚点 → ABILITY_HIT_NOT_READ（warning）。

### 11.21 模板 ID 一致性与覆盖兜底（RULE-56）

页面类型更名（`page-list-modal`→`list-modal` 等 6 项）后，Product Design 侧的 `coverage`/`capabilitySweep` 与页面的模板引用文本常滞后使用旧 ID，导致"既不报错也不生效"的静默漏判。本规则为此类漏判兜底。

**前置声明（条件式）**：声明顶层 `designContext`，或任一页面携带模板引用文本（`templateContract.templateSource`/`wireframe.layoutSource`）时启用。

**ID 归一（兼容识别）**：覆盖判定时旧 ID 自动归一为当前注册表 ID（`page-list-modal`→`list-modal`、`page-list-drawer`→`list-drawer`、`page-detail-drawer`→`detail-drawer`、`page-detail-log`→`log-detail-drawer`、`page-form-modal`→`form-modal`、`page-form-drawer`→`form-drawer`），保证 Product Design 声明即使仍写旧 ID，模板覆盖也照常被强制（RULE-43 生效，不静默跳过）。归一仅用于识别，不代表旧 ID 是合法产出。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| `productDesign.coverage[].appliesTo` 或 `capabilitySweep[].appliesTo` 声明了适用模板，但归一后未命中本次任何页面 | warning | TEMPLATE_COVERAGE_UNAPPLIED |
| `templateContract.templateSource`、`wireframe.layoutSource`、`restoreRequirement.components[].source` 等模板引用文本中出现已废弃旧 ID | warning | LEGACY_TEMPLATE_ID_REF |

**示例**：

```json
"designContext": {
  "productDesign": {
    "matched": true,
    "coverage": [
      {"capability": "template", "relation": "override", "appliesTo": ["page-list-drawer"]}
    ]
  }
}
```

上例页面 `templateContract.templateId=list-drawer` 时，`appliesTo` 归一后命中：该页必须 `templateBase=product` 且 `productTemplateRef` 非空（否则 RULE-43 阻断），且不产生 TEMPLATE_COVERAGE_UNAPPLIED。

错误示例：`appliesTo: ["detail-drawer"]` 但本次没有任何 `detail-drawer` 页面 → TEMPLATE_COVERAGE_UNAPPLIED（warning）；`layoutSource: "Common Design page-form-drawer"` → LEGACY_TEMPLATE_ID_REF（warning）。

### 11.22 表单单列布局闭环（RULE-57）

条件式启用：页面为**表单承载页**时启用——即模板为配置表单页（`page-form-config`）、下钻步骤条配置页（`page-form-stepper`）、表单弹窗（`form-modal`）、表单抽屉（`form-drawer`）之一，或页面含表单配置区块（sections 含 `formFields` 或区块标题/类型含"表单/配置项/录入"）。

口径（强制）：

- 表单配置项必须**单列**：每行一个配置项，label 在左、控件在右、**水平同一行**；容器形态（弹窗/抽屉/页面）不改变该口径；
- 禁止把两个及以上配置项画在同一行（含 `variants[].ascii`）；
- 表单布局真值以**已读取的 Common Design 表单规范**为准（本 Skill 不内置表单布局真值、不给表单类模板挂布局契约），结论须锚点级登记到页面 `codingGuide.designReferences` 并在 `readLedger` 命中 `status=read`；
- 控件形态（下拉面板变体、标签样式等）不在此规则内，按 11.19 / RULE-54 由 widget patterns 判定。

**动态表单列表分流（豁免口径）**：绑定条件、映射规则、审批流条件等"一行一个对象、一行多列"的动态列表 / 行内可编辑表格（IxProFormList）**不适用单列口径**——单列约束的是"两个独立配置项挤一行"，动态列表行内的多列是同一对象的多个字段。豁免分两层：

- 声明式：动态列表区块声明 `"formList": true`（区块级），或页面级 `"formListBlocks": ["<区块名>"]` 登记区块名；被声明区块内的字段同行多列不告警；
- 自动兜底：未声明时，同一行出现 >=2 个已声明字段且该行含行内删除/移除标记（`删除` / `[删]` / `移除` / `×`）→ 视为动态列表行，不告警；
- 未声明且无行内删除标记的同行多配置项，仍按 `FORM_LAYOUT_MULTI_COLUMN` 告警（保守口径，不放走真错误）。

拆解要求：动态列表区块在线框图中画"列头行（多列）+ 数据行（每行一个对象，行尾行内删除）"，并在区块标题注明"动态列表，一行一个对象"（见 03-demo-page-decomposition.md 4.3）。

校验项（均 warning，不阻断出图）：

| 错误码 | 触发条件 | 期望 |
| --- | --- | --- |
| `FORM_LAYOUT_MULTI_COLUMN` | 线框 ascii（含 variants）同一行出现 >=2 个已声明表单字段 | 每行一个配置项（label 左、控件右、水平同一行） |
| `FORM_LAYOUT_LABEL_NOT_INLINE` | 某行仅有字段名且无控件占位，下一行有控件占位且无字段名 | label 与控件在同一行 |
| `FORM_LAYOUT_BASIS_UNREAD` | 未按锚点登记表单规范依据，或该依据未在 `readLedger` 命中 `status=read`（index-only 视为未精读） | `designReferences` 含表单规范锚点且 `readLedger` 为 read |

字段名来源：sections 中 `formFields`（含页面级 `formFields`），未声明 `formFields` 时不做多列判定（避免误伤非表单区块）。

依据登记示例：

```json
{
  "codingGuide": {
    "designReferences": [
      {"source": "common-design", "ref": "<Common Design 表单规范文档>#<表单布局章节>"}
    ]
  },
  "designContext": {
    "readLedger": [
      {"ref": "<Common Design 表单规范文档>#<表单布局章节>", "status": "read"}
    ]
  }
}
```

错误示例：ascii 中 `策略名称 [____]    生效范围 [请选择]`（一行两字段）→ FORM_LAYOUT_MULTI_COLUMN；ascii 中 label 独占一行、控件在下一行 → FORM_LAYOUT_LABEL_NOT_INLINE；表单弹窗未登记表单规范依据 → FORM_LAYOUT_BASIS_UNREAD。正确豁免示例：`绑定条件（动态列表，一行一个对象）` 区块声明 `formList: true` 后，`绑定字段  取值  匹配方式` 列头行与 `[请选择]  [____]  [等于]  [删除]` 数据行均不告警。


### 11.23 详情页操作去重（RULE-58）

**目的**：详情类页面顶部概览卡片/对象摘要已承载的操作按钮（编辑/重启/删除等对象级操作），不得在底部按钮栏重复出现；底部按钮栏只保留页面级动作（关闭/上一个/下一个/取消/确定）。与 RULE-49（字段去重）同源：概览卡片已经承载的内容（字段或操作），不在同一页面的其他位置重复堆叠，避免同一动作在两处以不同形态出现、编码时重复实现。

**触发条件（条件式）**：页面声明了底部按钮栏（`footerActions` 非空），且存在**概览卡片/对象摘要区块**（区块 `type`/`title` 命中 summary-card / object-summary / 摘要卡片 / 对象摘要 / 概览卡片 等）并在该区块声明了 `actions`。两个条件任一不满足即跳过。

**判定口径**：

- 概览卡片操作取区块 `actions[]` 的操作名（`name`/`action`/`label`/`title` 任一），底部按钮栏操作取 `footerActions[]` 的操作名（`label`/`name` 任一）；
- 比较前做**同义归一**：编辑/修改/更改/维护 归一为「编辑」，重启/重新启动/启动 归一为「重启」，删除/移除/解绑 归一为「删除」，启用/开启、禁用/停用、导出、同步、复制/克隆等同理（别名词表见 `scripts/validate_demo_spec.py` 的 `DETAIL_ACTION_ALIASES`），避免"概览卡片写编辑、底部写修改"这类同义重复被漏判；
- 命中即告警 `DETAIL_SUMMARY_ACTION_DUPLICATE`（warning，不阻断出图）。

**豁免**：

- 页面级 `detailActionDedupExempt: ["重启"]`（数组，按操作名或归一名称匹配）；
- 区块级 `excludedActions` / `actionExempt`（在概览卡片区块内声明）。

**推荐写法**：对象级操作（编辑/重启/删除/导出等）只写在概览卡片区块的 `actions`；页面级动作（关闭/上一个/下一个/取消/确定）只写在 `footerActions`。两边职责不重叠即天然通过。

**正确示例**：

```json
{
  "sections": [
    {"title": "对象摘要", "type": "summary-card",
     "cardFields": [{"name": "策略名称", "iduxComponent": "IxText"}],
     "actions": [
       {"name": "编辑", "kind": "normal", "iduxComponent": "IxButton"},
       {"name": "重启", "kind": "high-impact", "trigger": "标准确认弹窗", "text": "确认重启该策略？"}
     ]}
  ],
  "footerActions": [{"label": "关闭", "kind": "close"}]
}
```

**错误示例（会被告警）**：

```json
{
  "sections": [
    {"title": "对象摘要", "type": "summary-card",
     "actions": [{"name": "重启"}]}
  ],
  "footerActions": [{"label": "关闭", "kind": "close"}, {"label": "重启", "kind": "normal"}]
}
```

上例「重启」已在概览卡片承载，又出现在底部按钮栏 -> `DETAIL_SUMMARY_ACTION_DUPLICATE`（warning）；应从 `footerActions` 移除，或改为仅在底部承载（概览卡片不再声明该操作）。


### 11.24 复用业务组件容器闭环（RULE-59）

**目的**：需求延伸出来的弹窗/抽屉/页面若命中 Product Design 业务封装组件（或代码识别已明确知道的业务封装功能），其样式以实现代码为准，本说明书**不再单独描述该容器**——不画线框图、不写页面内容区块、不写底部操作，只在**宿主页面**用一句话交代"点击 X 打开 Y（复用 <组件名>，不单独绘制）"。原因：自绘样式与业务封装实现不一致，会误导编码者按新样式开发，破坏与业务规范的一致性（如"资产适用规则检测"弹窗本就是业务封装功能，被自绘后 AI 按新样式实现）。

**适用范围（硬约束，不可扩大）**：仅适用于**需求延伸容器**——由宿主页面的动作触发、本身可能来自 Product Design 规范默认能力的容器，`trigger` 取值限定为：`按钮点击`、`表格字段点击`、`详情字段点击`、`行操作`、`导入`、`导出`。**需求直接点名的页面（主页面）不允许复用降级**，必须完整产出线框图与页面内容说明；容器必须有位于本次范围内的宿主页面入口，独立页面（无宿主入口）声明复用会被判为范围非法。

**写法**：

```json
{
  "id": "B04",
  "name": "资产适用规则检测",
  "type": "表单弹窗",
  "reuseBusinessComponent": {
    "decision": "reuse",
    "componentRef": "product-design/references/<文档>.md#资产适用规则检测组件",
    "hostPageId": "P01",
    "trigger": "按钮点击",
    "basis": "product-design"
  },
  "wireframe": {"templateId": "form-modal", "regions": [], "ascii": ""},
  "sections": [],
  "footerActions": [],
  "codingGuide": {
    "designReferences": [
      {"source": "product-design", "ref": "product-design/references/<文档>.md#资产适用规则检测组件"}
    ],
    "pageItems": [
      {"id": "B04-C01", "scope": "reuse-business-component", "name": "资产适用规则检测",
       "mode": "reuse", "target": {"path": "product-design", "export": "AssetRuleCheckModal"},
       "requirements": ["复用业务封装组件，不单独实现"],
       "acceptanceCriteria": ["样式以业务实现为准"]}
    ]
  }
}
```

宿主页面（P01）线框或内容说明中必须同时出现**容器名称（或 ID/组件名）**与复用标记（`复用`/`不单独`/`业务封装`/`直接使用`之一），例如"点击[资产适用规则检测]打开弹窗，复用 Product Design 组件，不单独绘制"。

**依据要求（与 RULE-43/54 一致，不新建真值源）**：

- `basis: "product-design"`：`componentRef` 指向的文档必须在 `codingGuide.designReferences` 中按 `source=product-design` 锚点级登记，且在 `designContext.readLedger` 命中 `status=read`（仅 `index-only` 不算）；
- `basis: "code"`：必须填写 `codeEvidence`（形如 `src/xxx#Symbol`）；
- `basis` 只允许 `product-design` / `code`。

**校验项**：

- 声明复用却仍自绘（`wireframe.ascii`、`wireframe.regions`、区块 `formFields`/`tableFields`/`detailFields`/`cardFields`/`filterFields`、`footerActions` 任一非空）-> `REUSE_CONTAINER_OVER_DESCRIBED`（**error**，阻断出图）
- 依据不可用（未锚点级登记 / 未精读命中 / `basis=code` 缺 `codeEvidence` / `basis` 取值非法）-> `REUSE_BASIS_UNREAD`（warning）
- 宿主页面未交代复用（无线框痕迹、无复用标记）-> `REUSE_HOST_NOTE_MISSING`（warning）
- 超出适用范围（`trigger` 非法、`hostPageId` 缺失或不在本次范围、容器无宿主入口）-> `REUSE_SCOPE_INVALID`（warning）
- 反向提示：容器（templateId 含 modal/drawer）已有宿主入口且 `designReferences` 已引用 Product Design 业务组件依据，却未声明复用 -> `REUSE_CANDIDATE_UNMARKED`（warning，提示确认是否应复用而非自绘）

**豁免与保留**：声明复用的容器不参与"必需区域 / 区域顺序 / 必需组件 / 弹窗抽屉外壳与底部 / 底部对齐与按钮顺序 / 线框绘制质量 / 线框区域绘制 / 表单单列布局"校验（这类校验都建立在"该容器要按模板自绘"的前提上）；但**模板契约（`type`↔`templateId`）与容器入口落位（`ORPHAN_CONTAINER`）仍然生效**——复用容器同样必须能被宿主页面找到。

**正确示例**：上例结构即为正确写法——容器无 ascii、无区块、无底部操作，宿主页面写明复用对象，容器保留一条 `mode=reuse` 的开发项指向业务组件。

**错误示例（会阻断）**：容器声明 `decision=reuse`，却仍写出 `wireframe.ascii`（如自绘"弹窗标题/策略名称[____]/确定"）、`sections[].formFields`、`footerActions` -> `REUSE_CONTAINER_OVER_DESCRIBED`（error），并可能连带 `REUSE_HOST_NOTE_MISSING`。此时应删除自绘内容，改为在宿主页面交代复用。


### 11.25 线框图底部按钮水平位置（RULE-60）

**目的**：Common Design 模板对底部操作区按钮声明了水平对齐（`footer.alignment`：`list-modal`/`form-modal` 为 **right**，`list-drawer`/`form-drawer`/`detail-drawer`/`log-detail-drawer`/`page-form-config`/`page-form-stepper` 为 **left**）。RULE-20 只对账 JSON 层 `footerContract.alignment` 声明、RULE-37 只查按钮出现顺序（主操作在左、次操作在右的行序），"**声明 right 却画到左边**"的水平位置漂移此前零校验。本规则把 ascii 实绘与模板对齐契约对账。

**判定口径**：以底部操作区上边框线（结构框线）的显示宽度为容器参照，对底部操作区各行提取按钮整体 span（模板按钮文案 + 自定义按钮形态），比较距左/距右留白：

- `right` 模板：按钮 span 明显偏左（距左留白 < 距右留白超出容差）→ 告警；
- `left` 模板：按钮 span 明显偏右 → 告警；
- 容差为 `max(4, 容器宽 12%)`：居中画法、窄容器等不可靠判定场景**静默跳过**，不引入误报；
- 无法判定时跳过：无结构框线（非字符画）、底部操作区无按钮 span、按钮出现顺序已错（RULE-37 已报）、启用 `override`、PD 模板页（契约以 `productTemplateRef` 为准）。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 模板要求右对齐（`alignment=right`），ascii 底部按钮画在左侧 | error | FOOTER_ASCII_ALIGNMENT_MISMATCH |
| 模板要求左对齐（`alignment=left`），ascii 底部按钮画在右侧 | error | FOOTER_ASCII_ALIGNMENT_MISMATCH |

**正确画法示例**（form-modal，右对齐——按钮贴右侧框线）：

```
+----------------------------------------------+
| 弹窗标题  新建策略                            |
+----------------------------------------------+
| 策略名称          [________________]          |
| 生效范围          [请选择]                    |
+----------------------------------------------+
|                        [确定] [取消]         |
+----------------------------------------------+
```

**错误示例**：同结构但底部按钮画成 `| [确定] [取消]              |`（贴左）→ FOOTER_ASCII_ALIGNMENT_MISMATCH（error），须把按钮整体移到右侧贴边。

### 11.26 平铺筛选组件横向顺序（RULE-61）

**目的**：Common Design 页面模板对筛选区的定义为：平铺筛选项从左到右固定 **时间/日期范围 → 下拉选择类（状态、类型、级别等）→ 搜索框（关键字输入）**，搜索框固定最右、禁止放首位或中间。此前顺序真值未进 skill、绘制靠自由发挥（高频把搜索框画在第一个），且无校验。本规则仅限**平铺筛选项**场景；筛选方式为高级搜索（IxProSearch）时筛选项收敛在组件内，不适用（互斥口径见 RULE-46）。

**判定口径**（ascii 行内启发式，warning 级）：

- 仅对页面筛选未声明为高级搜索（非 IxProSearch）的页面检查；混合筛选（filterMode=mixed）与复用业务组件容器页（RULE-59）跳过；
- 对含筛选语义的行（筛选/查询/过滤关键词或含搜索框痕迹的行）逐行检测：行内同时出现**搜索框痕迹**（关键字/搜索词/搜索框等 + 控件下划线）与**其他筛选控件痕迹**（时间范围/日期范围/范围控件、状态/类型/级别/请选择等选择类）且搜索框位置排在其前 → 告警；
- 时间范围与选择框二者的相对顺序不强判（避免臆造误报）；仅出现单一控件或判不出的行静默跳过；
- PRD 或 Product Design 明确指定其他顺序时，在页面声明 `filterOrderOverride`（一句话说明顺序来源）后豁免本检查。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 平铺筛选行内搜索框排在时间范围/选择框之前（如"关键字 [____] 状态 [请选择] 时间范围 [__~__]"） | warning | WIREFRAME_FLAT_FILTER_ORDER_MISMATCH |

**正确画法示例**：

```
筛选条件：  时间范围  [____ ~ ____]    状态  [请选择]    关键字 [________]
```

**错误示例**：同结构但写成 `筛选条件：  关键字 [________]    状态  [请选择]    时间范围  [____ ~ ____]`（搜索框置首）→ WIREFRAME_FLAT_FILTER_ORDER_MISMATCH（warning），须把搜索框移至该行最右；若 PRD 明确要求搜索框置首，在页面 `filterOrderOverride` 声明说明。

### 11.27 共用线框差异描述闭环（RULE-62）

**目的**：相同 UI 的页面（典型：同一对象的新增/编辑共用同一弹窗或抽屉布局，仅数据与标题不同）此前被要求各自完整绘制线框图，重复劳动且两份线框易漂移不一致。本规则给出正式豁免：主页面完整绘制，从页面不重绘、只描述差异；同时拦截"UI 不同却共用"的滥用（如新增与编辑对象不一样）。

**前置声明（条件式）**：页面声明顶层字段 `wireframeSharedWith`（主页面页面 ID）时启用；未声明的页面不启用本规则，仍按完整线框校验。配套字段 `wireframeDiff`（一句话差异说明）。

**口径**：

- 仅限两个页面 UI 完全一样（同模板 ID、同页面类型/容器类型、同布局），差异只在数据与标题；新增与编辑对象不一样（UI 不同）不得共用，须各自完整绘制；
- 主页面必须自身完整绘制线框（`wireframe.ascii` 非空），且不得再声明共用其他页面（禁止链式共享）；
- 从页面（声明 `wireframeSharedWith` 的页面）跳过骨架区域、区域顺序、绘制质量、区域标注、footer 顺序/对齐、表格按钮位置、表格列对齐、重复控件、平铺筛选顺序、表单布局等全部线框结构类校验；footer JSON 契约、组件契约、字段级表单契约仍正常校验；
- `wireframeDiff` 须写清本页与主页面的差异（标题、数据来源、回填字段等），缺失或为空告警；
- HTML 生成器在从页面线框区块渲染"与主页面共用线框 + 差异说明"。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| `wireframeSharedWith` 指向的主页面不存在于 `pages` | error | WIREFRAME_SHARED_TARGET_MISSING |
| 主页面模板 ID 或页面类型与从页面不一致（UI 不同不得共用） | error | WIREFRAME_SHARED_TARGET_MISMATCH |
| 主页面自身也声明共用（链式共享），或主页面未绘制完整 ascii | error | WIREFRAME_SHARED_HOST_NOT_DRAWN |
| `wireframeDiff` 缺失或为空 | warning | WIREFRAME_SHARED_DIFF_MISSING |

**示例（合法）**：P002（新增主机资产，form-modal，完整线框）；P003（编辑主机资产）声明 `"wireframeSharedWith": "P002"`、`"wireframeDiff": "标题改为「编辑主机资产」，表单回填既有数据"`，无 `wireframe.ascii` —— P003 不再触发骨架/绘制质量等结构告警。

**示例（错误）**：P003 为"编辑部门"（form-drawer）却声明共用 P002（form-modal）→ WIREFRAME_SHARED_TARGET_MISMATCH（error）：对象不同、容器不同，必须各自绘制。

### 11.28 设计规范补齐落位闭环（RULE-63）

**目的**：设计规范补齐（Product Design / Common Design 声明为需求已建设对象/页面类型固有、必备、默认存在或成对约束能力，需求未提及但默认纳入的能力，见 SKILL.md“设计规范完备性补齐”）此前只要求在对话框输出清单，未要求落进 demo-spec JSON，导致补齐项可能在后续页面设计与开发项中被静默遗漏。本规则把补齐项从“说了”推进到“落位”：每个 included 补齐项必须有本次设计落点 landingRef，且落点处能检索到补齐能力痕迹。

**前置声明（条件式）**：Design Context 顶层声明 `designCompleteness`（list，非空）时启用；兼容旧字段 `productDesignCompleteness`（仅含 product-design 来源的历史产物）。两个声明均缺失或为空时整条规则跳过，历史 JSON 不误伤。

**口径**：

- 每个条目为对象，字段：`capability`（补齐能力，非空字符串）、`appliesTo`（所属对象或页面，非空字符串）、`ref`（来源文档锚点，须含 `#`，如 `common-design/crud-pairing.md#手动新增删除成对`）、`source`（`product-design` 或 `common-design`）、`decision`（`included` 或 `excluded`，缺省为 `included`）、`reason`（excluded 时必填的排除原因）、`landingRef`（included 时的本次设计落点）；
- `landingRef` 支持两种格式：
  1. 开发项 ID（如 `P01-C01`）：在对应页面的 `codingGuide.pageItems[].id` 中查找，命中即通过；
  2. `<页面ID>#<操作/区块名>`（如 `P01#手动删除`）：页面 ID 须存在于 `pages`，且在该页可检索到补齐能力痕迹——`operations`、`sections[].actions` 行的 name/action/label、区块标题或字段名与落点名或能力关键词匹配；
- `excluded` 条目（含来源声明但决定剔除）须写 `reason`；剔除仅允许“用户明确不做”或“与需求业务事实冲突”；
- `ref` 锚点须在 `readLedger` 中以锚点级精读（`status=read`）命中；整篇已读（`#*`）亦视为命中；
- 条目最终随 `designContext` 写入 demo-spec.json（`designContext.designCompleteness`），生成阶段（SKILL.md Step 5/6）负责写入，本规则负责落位校验。

**校验项**：

| 场景 | 级别 | errorCode |
|---|---|---|
| 条目缺 capability/appliesTo/ref（无 `#`）或 source/decision 非法值 | error | COMPLETENESS_ENTRY_INVALID |
| included 条目 landingRef 缺失/为空、页面或开发项不存在、落点处检索不到补齐能力痕迹 | error | COMPLETENESS_ITEM_NOT_LANDED |
| excluded 条目缺 reason 或为空 | error | COMPLETENESS_EXCLUSION_REASON_MISSING |
| ref 未在 readLedger 锚点级精读命中 | warning | COMPLETENESS_BASIS_UNREAD |

**示例（合法）**：

```json
"designContext": {
  "designCompleteness": [
    {
      "capability": "手动删除",
      "appliesTo": "策略对象",
      "ref": "common-design/crud-pairing.md#手动新增删除成对",
      "source": "common-design",
      "decision": "included",
      "landingRef": "P01#手动删除"
    }
  ]
}
```

**示例（错误）**：同上但 `landingRef` 写 `"P01#批量删除"`，而 P01 线框与操作中只有“手动删除”，检索不到“批量删除”痕迹 → COMPLETENESS_ITEM_NOT_LANDED（error）：补齐项未实际落位，须把补齐能力落进页面操作/区块，或将 landingRef 修正为真实落点。

### 11.29 模板契约差异同步闭环（RULE-64）

**目的**：注册表（common-design-template-registry.json）是 Common Design 页面模板定义的机器可读快照，可能滞后于 Common Design 原文。resolver 同步规则承诺“不一致时以 Common Design 为准并记录差异”，本节把该承诺变成可执行、可校验的闭环：差异必须登记，登记后校验器以 Common Design 值为判定真值，禁止“照 Common Design 画被 error 拦、迁就快照却放行”的单向墙。

**前置声明**：`designContext.templateSync` 非空 list 时启用；未声明或为空时不启用，历史 JSON 不误伤。

**条目结构**：`{ templateId, field, registryValue, commonDesignValue, ref }`
- templateId：注册表已有模板 ID（模板 ID 以注册表为准）
- field：差异字段，当前支持 `footer.buttonOrder` / `footer.alignment`
- registryValue：登记时快照现值（供人工同步注册表，非校验依据）
- commonDesignValue：Common Design 原文值（buttonOrder 为按钮 kind 数组；alignment 为 left/right）
- ref：Common Design 模板定义锚点（须含 #）

**生效语义**：已登记字段在校验时以 commonDesignValue 覆盖注册表快照（RULE-20 JSON 对账与 RULE-37/60 线框判定）；照 Common Design 原文绘制不再被快照误拦；未登记的偏离仍按快照阻断（保护不弱化）。

**校验项**：

| 校验项 | errorCode | 级别 |
| --- | --- | --- |
| 条目字段缺失，或 field / commonDesignValue 取值非法 | TEMPLATE_SYNC_ENTRY_INVALID | error |
| templateId 不在注册表 | TEMPLATE_SYNC_TARGET_MISSING | error |
| ref 未在 readLedger 锚点级精读命中 | TEMPLATE_SYNC_BASIS_UNREAD | warning |

**示例（合法）**：

```json
"designContext": {
  "templateSync": [
    {
      "templateId": "list-modal",
      "field": "footer.buttonOrder",
      "registryValue": ["confirm", "cancel"],
      "commonDesignValue": ["close"],
      "ref": "common-design/references/02-template/01-page-types.md#list-modal"
    }
  ]
}
```

**示例（错误）**：同上但 `field` 写 `"footer.title"` → TEMPLATE_SYNC_ENTRY_INVALID（error）：field 仅支持 footer.buttonOrder / footer.alignment；同理 templateId 写成注册表不存在的 ID → TEMPLATE_SYNC_TARGET_MISSING（error）。

### 11.30 承载形式分流闭环（RULE-65）

**目的**：Common Design 的页面类型决策不止选"页面类别"，部分场景还内嵌承载形式分流链（如双容器场景的已配置内容承载：表格承载 vs 多卡片承载，且明文使用约束——"页面骨架使用卡片列表页模板，仅判为多卡片承载时使用，不得套用表格类页面模板"）。此前该判定只发生在对话框内部，不进 JSON 契约、无任何校验承载，AI 可在未读分流章节的情况下直接落默认基线模板（该选卡片承载却选了表格页）。本节把分流判定变成可执行、可校验的闭环：判定必须留痕、留痕与实际选型必须账实一致、特化承载模板"用卡必留痕"，并以可疑信号兜底复核。判定语义始终以 CD 分流链原文为准，校验器不硬编码任何 CD 词汇与路径——CD 新增分流章节或特化承载模板均无需改动校验器（模板侧仅需在注册表对应模板登记 `carrierTraceRequired: true`）。

**两部分触发**：

- 条目对账：`designContext.carrierSweep` 键显式声明时启用（含空 list，用于承载"声明了却全部未判定"的显式事实）；
- 可疑信号复核：始终启用（warning 级，不阻断）。

**条目结构**：`{ pageId, contextRef, dataTraits, decision, templateRef, reason }`

- pageId：pages 中已有页面 ID
- contextRef：CD 分流章节锚点（须含 #）
- dataTraits：非空对象，逐特征判定留痕（如 字段数/数据量/视觉丰富度）
- decision：CD 原文承载形式名（如"多卡片承载"）
- templateRef：判定落地的注册表模板 ID
- reason：一句话判定理由

**校验项**：

| 校验项 | errorCode | 级别 |
| --- | --- | --- |
| 条目字段缺失或非法（pageId 空、contextRef 无 #、dataTraits 非非空对象、decision/templateRef/reason 空） | CARRIER_SWEEP_ENTRY_INVALID | error |
| pageId 不存在于 pages，或 templateRef 不在注册表 | CARRIER_SWEEP_TARGET_MISSING | error |
| 判定模板与页面实际 templateId 不一致（双向对账） | CARRIER_SWEEP_MISMATCH | error |
| 使用注册表 carrierTraceRequired=true 的特化承载模板却无该页条目（用卡必留痕） | CARRIER_SWEEP_CARD_TRACE_MISSING | error |
| contextRef 未在 readLedger 锚点级精读命中（整篇 read 亦算） | CARRIER_SWEEP_BASIS_UNREAD | warning |
| 未声明 carrierSweep 且页面文本含第三方对接特征词（对接/厂商/第三方/平台/连接状态/对接进度/同步进度）却未留痕 | CARRIER_SWEEP_SIGNAL_REVIEW | warning |

**示例（合法）**：

```json
"designContext": {
  "carrierSweep": [
    {
      "pageId": "P01",
      "contextRef": "common-design/references/02-template/01-page-types.md#多卡片承载",
      "dataTraits": { "字段数": "少（仅连接名称/状态/操作）", "视觉丰富度": "含连接状态与平台图标" },
      "decision": "多卡片承载",
      "templateRef": "page-card-list",
      "reason": "字段少且需展示连接状态视觉，按 CD 分流章节判为多卡片承载"
    }
  ]
}
```

**示例（错误）**：同上但页面 P01 的 templateContract.templateId 为 page-table-basic → CARRIER_SWEEP_MISMATCH（error）：判定与落地账实不一致，须按 CD 分流链重新判定或修正页面模板；同理，使用 page-card-list 却写 `"carrierSweep": []` → CARRIER_SWEEP_CARD_TRACE_MISSING（error）。

### 11.31 关联改动同步闭环（RULE-66）

**目的**：需求命中"修改既有功能"时（典型：在已有表单里新增一个配置项），同一业务对象的关联视图必须同步呈现该字段——表单加了配置，表格汇总要有这一列，筛选区要有对应搜索项；确属不该同步的视图须逐项写明专业豁免理由。禁止静默遗漏。

**启用口径（条件式）**：`designContext.changeSync` 键声明时启用（含空数组——声明空数组即表示"本轮无关联改动条目"，反向复核对未触碰页面生效）；未声明 designContext 或无该键的 JSON 不启用，历史 JSON 不误伤。

**条目结构**（`designContext.changeSync` 数组，每项）：

```
{
  "sourceField": "所属分区",            // 必填，本次需求新增/修改的字段名
  "pageId": "P01",                     // 必填，触发字段所在页面 ID
  "views": ["form", "table", "filter"],// 必填，该字段涉及的对象关联视图枚举（form/table/filter/detail/card）
  "synced": [                          // 必填数组，可为空；同步登记
    {"view": "table", "landingRef": "P01#表格主体"},
    {"view": "filter", "landingRef": "P01#筛选区"}
  ],
  "excluded": [                        // 必填数组，可为空；豁免登记
    {"view": "detail", "reason": "仅列表态字段，详情侧已有原生信息块承载，避免重复"}
  ]
}
```

**landingRef 取值**：`<页面ID>#<区块标题或字段名>`（落点页面须可检索到该区块/字段痕迹）或开发项 ID（`codingGuide.pageItems[].id`）。

**豁免语义**：豁免是专业判断，不是遗漏出口——如密码字段不进表格列、时间戳不值得做搜索项、超长描述不进筛选条件但可进关键词搜索。excluded 缺 reason 视为遗漏（阻断）。

**校验表**：

| errorCode | 级别 | 触发条件 |
|---|---|---|
| CHANGE_SYNC_ENTRY_INVALID | error | 条目缺 sourceField/pageId/views 或 synced/excluded 非数组；synced/excluded 视图项缺字段或 view 取值不在 form/table/filter/detail/card |
| CHANGE_SYNC_TARGET_MISSING | error | pageId 不存在于 pages |
| CHANGE_SYNC_SOURCE_NOT_LANDED | error | sourceField 不在该页 sections 任何字段数组中（触发字段未落位，先按 RULE-36 落字段） |
| CHANGE_SYNC_NOT_LANDED | error | synced 落点指向不存在页面/开发项，或落点处检索不到区块/字段痕迹 |
| CHANGE_SYNC_EXEMPTION_REASON_MISSING | error | excluded 项缺 reason |
| CHANGE_SYNC_VIEW_UNCOVERED | error | views 枚举的视图未被 synced/excluded 覆盖 |
| CHANGE_SYNC_REVIEW | warning | 反向复核：未被条目触碰的页面中，表单字段均未出现在表格列与筛选项（字段别名/派生列属正常差异故仅告警，完整对账以 changeSync 条目为准） |

**范围边界**：只针对本次需求新增/修改的字段；存量字段的历史差异不属本规则范围，确属需要豁免的以 changeSync 条目留痕。

**示例（合法）**：见上方条目结构——form 视图字段自身落位（RULE-36 保证），table/filter 同步落点可检索，detail 豁免有理由，views 全覆盖 → 无 CHANGE_SYNC_*。

**示例（错误）**：同条目但 `"excluded": [{"view": "detail"}]`（缺 reason）→ CHANGE_SYNC_EXEMPTION_REASON_MISSING（error）；或 `"views": ["table", "filter", "detail"]` 且 detail 既不在 synced 也不在 excluded → CHANGE_SYNC_VIEW_UNCOVERED（error）。



### 11.32 小i提示内容义务（RULE-67）

**目的**：表单配置项有小 i 提示图标时，提示内容本身就是设计交付物——HTML 里只画图标不写内容，编码方只能猜文案或抄需求原文。本规则强制：**有小 i 就必须写明提示内容本身，并区分它解释的是控件还是 label**，禁止占位空话（"有"、"需要"、"待补充"、"见原型"）充数。

**启用口径（条件式）**：字段 `tips` 值含小 i 痕迹词（`小i` / `[i]` / `(i)` / `提示图标` / `小i提示` / `小i图标` / `i图标` / `tooltip` / `hover提示` / `悬浮提示`）时视为该字段声明了小 i 提示，规则对该字段启用；`tips` 无痕迹词（纯规则/联动文案）或字段无 `tips` 时整条跳过，历史 JSON 不误伤。

**写法**：表单字段 `tips` 直接写提示文案；需要声明小 i 的解释对象时，必须使用以下前缀：

- `control-tooltip 小i：<具体文案>`：解释控件的填写/选择方式、限制或影响，小 i 放在控件右侧，使用 `control-tooltip`。
- `abel-tooltip 小i：<具体文案>`：解释 label 对应的业务含义、统计口径或概念定义，小 i 放在 label 右侧，使用 `abel-tooltip`。

多条内容用换行符 `\n` 分行（渲染器逐行展示）。未使用这两个前缀的普通 `tips` 仍可表达一般提示、错误反馈或联动关系，但不声明小 i 的解释对象。

**校验项（warning，不阻断 code）**：

| errorCode | 触发 | 处理 |
|---|---|---|
| FORM_TIP_PLACEHOLDER | tips 去除痕迹词后无具体文案（<6 字或纯空话：有/需要/是/待补充/见原型/略） | 把具体说明文案写进 tips；若确实无提示内容则删除痕迹词 |
| FORM_TIP_AMBIGUOUS | tips 去除痕迹词后仅残留极短文本（如"长度64"），内容是否完整需人工复核 | 补全为完整提示文案 |

**履行豁免**：去除痕迹词后剩余文案 ≥6 字且非纯空话，视为已履行义务，不告警。

**范围**：仅表单字段（页面级 `formFields` 与含"表单/form"区块的 `formFields`/`fields`）。表格字段 `description` 与筛选项 `description` 的列语义不同（表格描述列/筛选项说明），不在本规则内。

**示例（合法）**：`{"name": "鉴权方式", "iduxComponent": "IxSelect", "rules": "必选", "tips": "control-tooltip 小i：用于实例鉴权，创建后不可修改"}` → 解释控件，放在控件右侧，无 RULE-67 告警；`{"name": "策略名称", "tips": "abel-tooltip 小i：用于说明策略名称的业务含义"}` → 解释 label，放在 label 右侧，无 RULE-67 告警。

**示例（错误）**：`{"name": "鉴权方式", "tips": "小i提示"}` → FORM_TIP_PLACEHOLDER（warning）；`{"name": "镜像源", "tips": "小i提示：待补充"}` → FORM_TIP_PLACEHOLDER（warning）。
### 11.33 Feature 契约落位闭环（RULE-68）

**目的**：Common Design Feature 业务功能层文档（如导入功能）声明功能契约——哪些结构**必须保留**、哪些**可按业务调整**、哪些**禁止出现**。设计命中该功能时，CD 是约束而非参考：契约条款必须落进设计并逐项对账，禁止把 Feature 文档当"风格参考"读过就算。同时补齐 AI 自评暴露的三个缺口：契约条款只校"读"不校"用"（RULE-43 只查精读不查落位）、"可调整"部分静默修改不可见、禁止模式无从检查。

**启用口径（条件式）**：`designContext.featureContract` 键声明时启用（含空数组）；未声明 designContext 或无该键的 JSON 不启用，历史 JSON 不误伤。触发义务在 resolver：需求命中的 Feature 文档**含功能契约章节**时必须登记（Feature 文档不含契约章节则正常精读、不产生条目）。

**条目结构**（`designContext.featureContract` 数组，**按 source 文档分组**——一份 Feature 契约一个条目，落点摊平在 appliedTo）：

```
{
  "source": "<Feature文档路径>#<功能契约章节锚点>",   // 必填，含 # 锚点；契约条款的唯一依据
  "appliedTo": [                                     // 必填非空数组：必须保留的契约条款逐项落点
    {"pageId": "P06", "item": "阶段时间轴", "landingRef": "P06#阶段时间轴"},
    {"pageId": "P08", "item": "导入进度展示", "landingRef": "P08#导入进度"},
    {"pageId": "P09", "item": "三态结果呈现", "landingRef": "P09#variant-partial"}
  ],
  "adjustments": [                                   // 可选数组（可空）：可按业务调整部分的调整留痕
    {"item": "分批阈值", "from": "固定 100 条", "to": "可配置", "reason": "业务方按资产量级分批，固定值不满足"}
  ],
  "forbidden": [                                     // 可选数组（可空）：禁止出现的模式，逐条从契约原文抄录
    {"pattern": "合并导入阶段"}
  ],
  "uiBlueprint": [                                   // 可选数组：界面蓝图对账（Feature 文档含分步线框图时必须逐界面登记，禁止选择性登记）
    {"screen": "步骤1-选择导入对象", "pageId": "P06",
     "structuralElements": ["步骤条（3步）", "对象选择列表", "已选计数", "下一步按钮"]}
  ],
  "reason": "需求包含导入既有业务对象，命中该 Feature 文档的功能契约"   // 必填，为何该契约适用本需求
}
```

**landingRef 取值**：`<页面ID>#<区块标题或字段名>`（落点页面须可检索到该契约结构痕迹，且 `#` 前页面 ID 必须与 pageId 一致）或开发项 ID（`codingGuide.pageItems[].id`）。

**三级条款语义**：

- **必须保留（appliedTo）**：契约明文"必须/一定要有"的结构。逐项登记页面落点，落点处检索不到痕迹视为未落位（阻断）。custom 模板不豁免本检查——契约约束独立于模板 override。
- **可按业务调整（adjustments）**：契约明文"可根据实际业务修改"的部分。沿用 CD 原结构则无需登记；**只要调整就必须留痕**（CD 原结构 from -> 本设计调整 to -> 业务理由 reason），无理由调整视为静默偏离契约（阻断）。结构调整偏离契约时须在确认点向用户呈现并确认。
- **禁止出现（forbidden）**：契约明文"禁止/不得出现"的模式。**声明式机制**：AI 从契约原文逐条抄录 pattern 为数据，校验器对全部页面文本做检索，命中即阻断——禁止模式清单由 CD 契约承载并演化，校验器零 CD 词汇硬编码，CD 新增禁止项零改动。pattern 抄录粒度以契约原文短语为准（禁止把宽泛词如功能名单字抄成 pattern，避免误伤）。

**校验表**：

| errorCode | 级别 | 触发条件 |
|---|---|---|
| FEATURE_CONTRACT_ENTRY_INVALID | error | 条目非对象；source 缺失或不含 #；appliedTo 非非空数组；appliedTo 项非对象或缺 pageId/item/landingRef；adjustments 项非对象或缺 item/from/to；forbidden 项非对象或缺 pattern；reason 缺失 |
| FEATURE_TARGET_MISSING | error | appliedTo 项 pageId 不存在于 pages |
| FEATURE_PRESERVE_MISSING | error | landingRef 指向不存在页面/开发项；`#` 前页面 ID 与 pageId 不一致；落点处检索不到 item 痕迹 |
| FEATURE_ADJUSTMENT_UNREASONED | error | adjustments 项缺 reason（无理由调整视为静默偏离） |
| FEATURE_FORBIDDEN_PATTERN | error | forbidden 声明的禁止模式词元（按标点/空白拆分、长度≥2）出现在任一页面文本（线框/区块/字段/操作） |
| FEATURE_BASIS_UNREAD | warning | source 未在 readLedger 中锚点级精读命中（status=read） |
| FEATURE_UI_BLUEPRINT_INVALID | error | uiBlueprint 非数组；界面条目非对象或缺 screen/pageId；structuralElements 非非空数组或元素为空 |
| FEATURE_UI_BLUEPRINT_NOT_DRAWN | warning | 界面落位页无 wireframe.ascii（含 variants）且未声明 wireframeSharedWith 共用线框 |
| FEATURE_UI_BLUEPRINT_ELEMENT_MISSING | error | 结构元素在落位页全文（线框/区块/字段）检索不到——Feature 线框结构未落位 |
| FEATURE_UI_BLUEPRINT_NOT_IN_WIREFRAME | warning | 结构元素未在 ascii 命中但在页面其他文本命中——疑似只是文字提及未画进线框 |

**界面蓝图对账（uiBlueprint，第四维度）**：CD Feature 文档对功能绘制了详细分步线框图（每个步骤界面、进度页、结果页）时，这些线框是**结构资产**而非参考图——设计说明书的线框图必须按原图结构绘制。落地机制：AI 精读 Feature 线框图后**逐界面登记**一个 `uiBlueprint` 条目（screen=界面名、pageId=落位页、structuralElements=该界面的结构元素清单，如步骤条/对象选择列表/进度条/异常行标记/操作列），校验器对每个结构元素做三层检索：**ascii 命中 → 通过；未画进 ascii 但页面其他文本命中 → FEATURE_UI_BLUEPRINT_NOT_IN_WIREFRAME（warning，疑似只是文字提及）；全文检索不到 → FEATURE_UI_BLUEPRINT_ELEMENT_MISSING（error）**。落位页未绘制线框图给 FEATURE_UI_BLUEPRINT_NOT_DRAWN（warning）。全量登记义务：Feature 含分步线框图时**每个界面必须一个条目**，禁止选择性登记——漏登记整个界面是机器盲区（校验器不知道 CD 原图有几个界面），由本义务条款约束，精读时先数清界面数再逐一登记。诚实边界：元素"画了但画得不像"（如步骤条画成 tabs）机器不判定，结构形态保真由 resolver 义务（线框按 Feature 原图结构绘制）与 Step 7 确认点对照兜底。Feature 文档无线框图（纯文字契约）时不需要 uiBlueprint。

**机制通用性**：规则不认识任何具体功能词——任何 Feature 文档的契约都走同一结构；CD 新增 Feature 文档或新增契约条款零代码改动。禁止模式检索的语义真值在契约原文（AI 精读后声明），校验器只做账实一致与留痕完整性。

**范围边界**：featureContract 是 Feature 级声明（一份契约横跨多个页面落点），不是页面级——不要按页面拆成多个条目重复声明同一 source；确认点对照（CD 原结构 / PRD 改动 / 业务事实必须改 / 结构偏离待确认）在 Step 7 确认环节呈现。

**示例（合法）**：见上方条目结构——appliedTo 落点处可检索到契约结构、adjustments 有理由、forbidden 未命中、source 精读命中 → 无 FEATURE_*。

**示例（错误）**：`"adjustments": [{"item": "分批阈值", "from": "固定 100 条", "to": "可配置"}]`（缺 reason）→ FEATURE_ADJUSTMENT_UNREASONED（error）；`"forbidden": [{"pattern": "合并导入阶段"}]` 且某页面线框含"合并导入阶段"→ FEATURE_FORBIDDEN_PATTERN（error）；appliedTo 落点 `"P06#不存在区块"` → FEATURE_PRESERVE_MISSING（error）。uiBlueprint 条目 `{"pageId": "P06", "structuralElements": []}` → FEATURE_UI_BLUEPRINT_INVALID（error）；结构元素"导入进度条"页面全文检索不到 → FEATURE_UI_BLUEPRINT_ELEMENT_MISSING（error）；元素"阶段时间轴"只在区块描述提及、未画进 ascii → FEATURE_UI_BLUEPRINT_NOT_IN_WIREFRAME（warning）。

### 11.34 概览区形态还原闭环（RULE-69）

**目的**：概览表格页（page-table-overview）与概览左树表格页（page-table-overview-tree）的概览区在 Common Design 中定义了多种形态（数字统计型/饼图/折线图/条形图等），但历史上概览区块只是"纯文字区块"——形态枚举在拆解、JSON、线框图、HTML、codingGuide 全链路均无结构化承载，AI Coding 只能拿到一个通用卡片框描述，无法还原正确样式。本规则把概览形态作为结构化契约贯穿全链路：拆解时声明形态、JSON 落字段、线框图画形态痕迹、HTML 渲染指标表、校验器对账声明与绘制。

**启用口径（条件式）**：页面 `templateId` 命中注册表中含 `overviewVariants` 的模板（当前为 page-table-overview / page-table-overview-tree），或 wireframe.regions 含 `templateRegion: overview` 区域时启用；其他页面跳过，历史 JSON 不误伤。复用业务组件容器页（RULE-59）、声明 `wireframeSharedWith` 的从页面（RULE-62，主页面承担）、PD override 页（模板结构以 Product Design 为准）跳过本规则。

**字段契约**（概览区块级声明）：

```
{"title": "概览统计区", "type": "概览区",
 "overviewStyle": "stat-number",              // 形态值：注册表 overviewVariants.styles 的 id（stat-number/pie-chart/line-chart/bar-chart）
 "overviewMetrics": [                          // 指标数组：图表形态时为图表承载的指标/维度，统计型为统计卡指标
   {"name": "事件总数", "display": "数字", "iduxComponent": "IxCard", "description": "0值正常展示"},
   {"name": "风险等级分布", "display": "饼图占位", "iduxComponent": "以已读取Common Design组件映射表为准", "description": "按风险等级统计占比，图例：高/中/低"}
 ]
}
```

- `overviewStyle`：概览区形态，取值必须是页面命中模板在注册表 `overviewVariants.styles` 中登记的 `id`（形态枚举以精读 Common Design 模板文档原文为准，禁止凭经验新增形态值）；
- `overviewMetrics`：概览区承载的指标数组，每项含 `name`（指标名）、`display`（展示形式）、`iduxComponent`（组件）、`description`（说明，含取值/维度/图例/交互）；图表形态（drawKind=chart）的指标在此声明维度与图例，编码阶段据此还原图表；
- `overviewStyleExempt`：页面级豁免声明（对象数组，每项含 `reason`），仅限用户明确确认不声明概览形态时使用。

**线框图形态痕迹要求**：概览区在 ascii 中不能只画一个空卡片框——按声明形态绘制可辨识痕迹：

- 数字统计型（stat-number）：概览区画统计卡行，每张卡"指标名 + 数字"（如 `事件总数 42`）；
- 图表形态（饼图/折线图/条形图）：概览区画图表占位框，框内标注形态名与维度（如 `[饼图：风险等级分布]`）；
- 组合形态：页面声明多个概览区块时按各区块形态分别绘制。

**校验表**：

| errorCode | 级别 | 触发条件 |
|---|---|---|
| OVERVIEW_STYLE_INVALID | error | 区块声明的 `overviewStyle` 值不在页面命中模板 `overviewVariants.styles` 的 id 集合（含模板无 overviewVariants 却声明形态值） |
| OVERVIEW_STYLE_MISSING | warning | 启用页面的概览区块均未声明 `overviewStyle`（形态信息缺失，AI Coding 只能自绘） |
| OVERVIEW_CHART_STYLE_NOT_DRAWN | warning | 声明图表形态（drawKind=chart）但 ascii（含 variants）中检索不到该形态名痕迹（疑似只写文字未画进线框） |
| OVERVIEW_METRIC_COMPONENT_MISSING | warning | `overviewMetrics` 项缺 `name`、`iduxComponent` 或 `description` |

**与既有规则的关系**：RULE-32/33 只验证概览区"画没画"，本规则验证"画成什么形态、与声明是否一致"；RULE-41 管字段键形态对位，本规则的 `overviewMetrics` 是概览区块的专用渲染键；模板组件契约（requiredComponents.overview=IxCard）管容器组件，`overviewMetrics[].iduxComponent` 管指标级组件（图表类组件名以已读取 Common Design 组件映射表为准，本 Skill 不保存组件映射清单）。

**示例（合法）**：概览页声明 `"overviewStyle": "pie-chart"`，overviewMetrics 声明维度与图例，ascii 概览区画 `[饼图：风险等级分布]` 占位框 → 无 OVERVIEW_*。

**示例（错误）**：`"overviewStyle": "radar-chart"`（注册表无此 id）→ OVERVIEW_STYLE_INVALID（error）；概览页所有区块均无 overviewStyle → OVERVIEW_STYLE_MISSING（warning）；声明 `"overviewStyle": "line-chart"` 但 ascii 概览区只有空卡片框 → OVERVIEW_CHART_STYLE_NOT_DRAWN（warning）；`"overviewMetrics": [{"name": "事件总数"}]`（缺组件与说明）→ OVERVIEW_METRIC_COMPONENT_MISSING（warning）。

### 11.35 区域规范精读闭环（RULE-70，双轨制 v2）

**目的**：当前依据强制读取机制（RULE-43/54/57）都是"结果触发"——AI 做了某个判定（登记了依据、选了形态、写了表单布局）才回头查依据是否精读。这存在结构性漏洞：页面明显有表格，但 AI 压根没读对应规范文档，设计说明书照常输出，规范真值（如"操作列最多放 3 个、超出收进更多"）整体缺失，后续开发直接按 AI 经验自绘。RULE-70 把触发方式反转为**存在性触发**：页面拆出了某类区块，该区域的规范依据就必须已声明并精读，不依赖 AI 先做判定。

**双轨制（关键设计）**：本 Skill 不预置、不维护任何规范文档路径——规范分布在 Common Design / Product Design 的多个目录（组件映射、形态判定、表格/表单/导航/信息层级判断等）且随版本演进，"读什么"的权威是**运行时实际加载的 CD/PD 内容**。因此判定分两轨：

1. **权威轨（regionBasisDeclarations）**：AI 在读取实际加载的 CD/PD 内容后，于 `designContext.regionBasisDeclarations`（或页面级同名字段）登记各区域依据声明：`{ "region": "<区域键>", "ref": "<实际加载的 CD/PD 规范文档路径>#<锚点>", "source": "common-design|product-design" }`。ref 由 AI 从当前实际加载目录取，本 Skill 不校验其指向。
2. **兜底轨（registry 区域识别枚举）**：`regionReadingContract.regions` 仅登记「区域识别枚举」（table/overview/tree/form/filter/steps/detail/nav 的 label/desc），用于区域命中判定与提示文案，**不含任何文档路径**。

**启用条件（条件式）**：页面 `sections`（区块 type/title）命中区域识别枚举（注册表登记枚举 ∪ 校验器内置识别枚举）。`wireframe.regions` 的 templateRegion 属模板必需骨架（由模板契约管辖），不触发本规则——避免每张表格页都强制声明筛选等骨架规范；声明触发面与设计决策面一致（sections 才是 AI 设计决策载体）。

**判定（双 errorCode）**：

| 情形 | 级别 | errorCode |
|---|---|---|
| 命中区域，但声明池（designContext 与页面级 regionBasisDeclarations 合并）无该区域任何声明 | warning | REGION_BASIS_UNDECLARED |
| 有声明，但 ref 未在 readLedger **锚点级**精读命中（status=read 且锚点一致；`#*` 整篇已读覆盖任意锚点） | warning | REGION_BASIS_UNREAD |
| 同文档仅读索引（index-only）或只读了另一小节 | warning | REGION_BASIS_UNREAD |
| 声明 ref 锚点级 read 命中（或该文档 `#*` 整篇 read） | 通过 | - |

**豁免**：复用业务组件容器页（RULE-59）、PD override 页、`wireframeSharedFrom` 从页面（主页面承担）跳过；页面级声明 `regionBasisExempt: {reason: "..."}` 豁免；历史 JSON 无 designContext 不启用（不误伤）。

**契约边界**：registry 只登记区域识别枚举、不登记「区域 → 必读文档」映射；规范真值以精读原文为准。表单区块的布局依据由 RULE-57 单独承载，筛选项控件选择依据由 RULE-54（widget patterns）承载——这些结果的依据校验不因本规则重复告警（本规则只查"区域依据是否已声明并精读"）。

**示例**：页面拆出"事件表格区"（type 含"表格"），regionBasisDeclarations 无 table 声明 → REGION_BASIS_UNDECLARED（message 提示按当前实际加载的 CD/PD 目录确认表格相关规范）；AI 在 `designContext.regionBasisDeclarations` 补 `{region: "table", ref: "<CD/PD 实际路径>#<表格锚点>", source: "common-design"}` 但 readLedger 未登记该锚点 read → REGION_BASIS_UNREAD；补 `{"ref": "<同路径>#<表格锚点>", "status": "read"}`（或该文档 `#*` 整篇 read）后通过，精读结论（操作列收纳等）随之进入设计依据。
### 11.36 表格行内操作收纳检验（RULE-71）

**目的**：RULE-70 保证表格规范已精读，本规则对最易踩坑的操作列做结果性兜底检验——行内操作超过收纳阈值仍平铺时提醒收敛，防止列宽挤压、操作溢出换行进入编码。

**行内操作来源**（按优先级）：
1. 区块 `rowActions` 数组（行内操作专用键，渲染器渲染为"行内操作（操作列）"表）；
2. `actions[].scope = "row"` 的项（显式标记行内）；`scope = "toolbar"` 的项不计入；
3. 两者均未声明时以区块 `actions` 总数启发判定，并在告警 message 提示用 `rowActions` 或 `actions[].scope` 显式区分。

**判定**：行内操作数量超过阈值（默认 3；区块或页面 `actionColumnLimit` 可覆盖）且未声明收纳 → `ACTION_COLUMN_OVERFLOW`（warning）。收纳豁免：区块声明 `actionOverflow: true`，或 description/interactionNotes/线框 ascii 中已含"更多"收纳痕迹。

**口径边界**：本 Skill 不内置规范真值数值，阈值 3 仅为通用提醒口径，收纳规则真值以已读取的 Common Design 表格规范为准（由 RULE-70 保证已精读）。

**示例（告警）**：表格区块 rowActions 声明 5 个操作、无收纳声明 → ACTION_COLUMN_OVERFLOW（warning，fix 建议收纳进"更多"并声明 actionOverflow）；**示例（通过）**：5 个操作但 description 写明"超出部分收进更多菜单"、区块声明 `actionOverflow: true` → 通过。

### 11.37 字段合并承载声明（RULE-36 扩展：mergedFields）

**目的与语义**：需求文档要配置的字段与界面配置项是**包含关系而非一一对应**——设计手法可以把多个需求配置项合并为一个界面配置项承载（信息完整承载即算覆盖）：地理位置要求配置国家/地区/省份/城市，可合并为"地理位置"一个级联配置；执行周期的周期类型/每周几/时间，可合并为"执行周期"一个复合配置。早期 RULE-36 只做字段名字面匹配（精确/双向包含），合并字段与源字段零交集会被误判 REQUIRED_FIELD_MISSING（error），逼出两个错误行为：把级联拆回独立配置项（违背设计手法），或滥用 excludedFields（其语义是"不展示"，合并明明展示了）。本节在不削弱遗漏检测的前提下放开合并自由。

**契约**：页面对象新增 `mergedFields` 映射（字段名 → 合并声明）：

```json
"mergedFields": {
  "国家": { "into": "地理位置", "note": "国家/地区/省份/城市合并为地理位置级联选择器" },
  "地区": { "into": "地理位置", "note": "同上" },
  "省份": { "into": "地理位置", "note": "同上" },
  "城市": { "into": "地理位置", "note": "同上" },
  "联系人": { "into": ["联系人姓名", "联系电话"], "note": "复合字段一拆二承载" }
}
```

- `into`：合并去向，字符串（多合一）或字符串数组（一拆多/多对多）；**必须全部命中本页面实际落位字段数组**（tableFields/formFields/filterFields/cardFields/fields/detailFields 的真实字段名，区块级或页面级均可）；
- `note`：合并手法说明（合并为什么控件形态、承载关系），专业判断留痕；
- 一个 into 承接多个源字段是正常场景；合并声明与 excludedFields 语义互斥——排除是"不展示"，合并是"换形态展示"，into 不指向被排除字段。

**判定链**（RULE-36 对每个 requirementFieldNames 字段依次判定）：落位字段数组字面命中 → 通过；excludedFields 排除 → 通过；mergedFields 有声明且 into 全部命中真实落位字段 → 通过；否则 REQUIRED_FIELD_MISSING（error）。into 未全部命中（拼错/指向被排除字段/为空）给 MERGED_FIELD_TARGET_MISSING（warning）且该字段仍按缺失阻断——防止声明一个不存在的目标骗过校验。双向包含启发（"联系人" in "联系人姓名"）对多数一拆多场景自然兜住，零交集拆分用 into 数组显式声明。

**机制边界**：校验器不硬编码"哪些字段允许合并、合并成什么控件形态"——那是设计判断，真值在已读取的 Common Design 表单/组件规范（如级联选择器适用场景），mergedFields 机制只管"合并必须逐字段显式登记 + 去向真实存在"，任何字段名、任何业务领域通用，新合并场景无需改 Skill。字段合并时 `requirementOptionSets` 应改按 into 字段名（合并后形态）声明选项集；按源字段名声明的选项集因字段名零交集校验会静默跳过（不误伤也验不到），AI 侧须自觉换名。

### 11.38 表格列属性承载（RULE-72）

**目的与语义**：Product Design / Common Design 表格规范有时对列明确登记了展示顺序、默认显示/隐藏、固定到列首/列尾的要求（如"序号列默认隐藏，多选/序号/等级/名称默认固定到列首"）。设计说明书必须有承载处，否则这类规范真值在拆解时丢失、Coding 阶段只能自拟。当前 skill 之前无承载（tableFields 只有展示形式/组件/形态/编号），本节补齐：**列属性三键**。

**契约**：`tableFields` 字段项新增三个可选键，**仅在已读取的 Common Design / Product Design 表格规范明确登记了对应要求时填写**（来源随 RULE-70 表格区域依据链保证，字段级不重复登记锚点）；本 Skill 不内置任何顺序/显隐/固定规则，规范未要求的列禁止编造、不写这些键，留空即正确：

```json
"tableFields": [
  { "name": "多选", "display": "多选框", "iduxComponent": "IxCheckbox", "columnFixed": "left", "order": 1 },
  { "name": "序号", "display": "序号", "iduxComponent": "IxText", "columnVisible": "hidden", "columnFixed": "left", "order": 2 },
  { "name": "等级", "display": "标签", "iduxComponent": "IxTag", "columnFixed": "left", "order": 3 },
  { "name": "名称", "display": "文本", "iduxComponent": "IxText" }
]
```

- `order`（展示顺序，非负数字）：CD/PD 明确列顺序时登记；未要求的列不写，保持自然顺序；
- `columnVisible`（默认显隐）：`"show" | "hidden"`——如序号列默认隐藏；
- `columnFixed`（固定位置）：`"left" | "right"`——固定到列首/列尾。

**展示**：生成器在表格字段表"组件编号"列右侧新增**"列属性"列**（HTML 与 Markdown 同步），三键聚合展示（形如 `顺序 1 · 固定列首`、`默认隐藏 · 固定列首`），未声明属性的列留空。线框 ascii 表头画默认态：`columnVisible: "hidden"` 的列不画进表头行（口径引导，不做一致性校验）。

**校验（RULE-72，双 errorCode，warning）**：
- `INVALID_COLUMN_ATTR`：`columnVisible` 非 show/hidden、`columnFixed` 非 left/right、`order` 非非负数字——登记了非法值等于没登记，提醒修正（防拼错静默失效）；
- `COLUMN_ORDER_CONFLICT`：同区块多个字段声明相同 `order`——顺序冲突说明登记错误；
- 不做"必须有 CD/PD 依据"的字段级校验（RULE-70 已保证表格规范锚点级精读，字段级再查属过度设计）。

### 11.39 线框图绘制口径补充（树组件操作位置 / 选择框筛选画法）

**目的**：两类高频绘制偏差——左树组件的操作被画在组件底部、平铺选择框筛选画出前置标签——都会让 Coding 阶段还原出错误组件形态。两者的真值都在 Common Design 组件规范（树组件的操作位置约定、选择框组件的展示约定），本节传导为绘制口径，不内置规则数值、不做文本级校验（ascii 解析树容器内部结构与"[] 前紧贴文字是否为 label"不可靠，误报会伤害机制可信度，以口径 + 正反示例传导）。

**树组件操作位置**（左树表格页、概览左树表格页等含树区域的页面）：树组件的操作分两级，口径不同——

- **全局操作**（如新增树）：画在**组件标题栏右侧区域**（通常一个新增图标，多个操作收纳进"更多"图标），**禁止画在树组件底部**——操作底部栏不是 Common Design 树组件的形态，画了会导致 Coding 在树底部实现操作按钮。画法：

```
规范画法：│ 组织结构树        [+] [···] │
违规画法：│ 组织结构树                  │（树底部又出现 [新增] [批量导入] 按钮行）
```

- **节点级操作**（新增子组、编辑、删除等单行操作）：是**组件自带效果**——统一为单行最右侧"更多"图标收纳全部节点操作，**线框图不画**：不在节点行画 [···]/操作列，更不因节点支持操作而在树组件内外画额外操作栏（底部/侧边）。节点操作诉求写进树区域的**内容区描述**（如"节点支持新增子组、编辑、删除操作，单行最右侧更多图标收纳，组件自带"），Coding 由组件自带能力保证。节点操作不画进线框**不构成操作缺失**——操作的信息承载在内容区描述与操作表中（RULE-50 照常登记触发方式/组件/文案），线框只画全局操作。

操作位置与收纳规则的真值以已读取的 Common Design 树组件规范为准（RULE-70 tree 区域依据链保证精读过），本节口径为通用形态传导，CD 规范有更细约定时以 CD 为准。不做"禁止画节点操作"的文本级校验——ascii 中节点行尾与标题栏右侧的 [···] 无法可靠区分，误报率高，以口径传导。

**筛选区组件一律无前置 label**（平铺筛选区，非高级搜索）：筛选区的所有筛选组件（选择框、输入框、日期时间范围）实现规范中都**不显示前置标签文字**，标签形态会导致开发出"账号状态[全部]"这类带前置文字的错误组件外观；条件/范围语义全部并入组件内，行首仅保留"筛选："作为行的标识（行前缀不是组件 label）。按组件类型分三种画法：

- 选择框（下拉单选/多选）：条件名并入默认选项文案 → `[全部账号状态] [全部客户端权限]`
- 输入框：搜索范围写进输入框 placeholder 语义 → `[搜索用户名/显示名]`
- 日期时间范围：组件显示默认日期范围即可辨识，无需 label → `[最近7天 ~ 今天]`

```
规范画法：筛选：[全部账号状态] [搜索用户名/显示名] [最近7天 ~ 今天]
违规画法：筛选：账号状态[全部] 关键字[请输入] 日期时间范围筛选：[最近7天 ~ 今天]
```

**线框画法与组件说明并行不冲突**：筛选字段表格（filterFields）照常写清每个筛选的组件名、选项范围、默认值、匹配方式（混合筛选中独立日期时间范围组件的组件说明也照常），"说明在表格、画法无线框 label"。展示约定的真值以已读取的 Common Design 筛选区/选择框规范为准。

### 11.40 组件编号覆盖对账（RULE-73）

**目的与语义**：`iduxComponentVariantId` 的既有校验（RULE-54）是**结果触发**——COMPONENT_VARIANT_MISSING 只在判定说明文本中已出现编号 token 时才能发现漏填；若读取组件映射表时压根没注意编号列，判定文本无编号、启发式空转、静默遗漏。与本 Skill 不内置 CD 内容的约束合起来，需要 AI 把"查过编号"这件事显式留痕，才能把"有编号不能遗漏"变成机械可查。本节加**声明轨**：读取 Common Design / Product Design 组件映射表后，按本页实际用到的组件登记**编号覆盖声明** `componentVariantCoverage`，校验器做**存在性对账**（不依赖判定文本是否提及编号）。

**契约**：顶层 `designContext.componentVariantCoverage` 或页面级 `componentVariantCoverage`（页面级优先）：键=组件名（基础名，如 `IxTag`），值=映射表中**登记了变体编号的形态名数组**；**空数组=该组件在映射表无任何编号登记**：

```json
"componentVariantCoverage": {
  "IxTag": ["深色标签", "描边标签"],
  "IxButton": []
}
```

**判定链**（对每个已选形态 `iduxComponentForm` 的字段，组件基础名命中声明时）：

- 选用形态（两段式按子串匹配，如"深色标签（支持新增）"命中"深色标签"）在覆盖清单内 → `iduxComponentVariantId` 必填，缺给 COMPONENT_VARIANT_COVER_MISSING（warning，存在性判定编号遗漏）；
- 选用形态不在清单内（声明为无编号）却填了编号 → COMPONENT_VARIANT_COVER_UNEXPECTED（warning，与覆盖声明矛盾）；
- coverage 结构非法（非对象/值非数组）→ COMPONENT_VARIANT_COVER_INVALID（warning，防拼错静默失效）；
- 未声明 coverage 的页面不触发本规则，回退既有启发式（COMPONENT_VARIANT_MISSING）。

**机制边界**：清单值以 Common Design / Product Design 组件映射表实际登记为准（组件映射读取本身受 RULE-54 两层依据链管辖），本 Skill 不内置哪些形态有编号；空数组即"查过、没有"，字段不填编号完全合法——有编号遗漏与无编号误伤同时兜住。乱声明没有好处：声明有编号就真得逐字段填编号。

### 11.41 已有页面增量修改边界闭环（RULE-74）

**目的**：防止“在已有页面上修改”的设计说明书因线框边界不清，被 Coding AI 误解为整页重构授权，进而改动需求范围外的存量结构、字段、交互、样式或数据逻辑。

**启用口径（条件式）**：页面顶层 `changeMode` 等于 `modify-existing` 时启用；新建页面或历史 JSON 未声明该值时跳过，不误伤。

**结构化契约**：

```json
"changeMode": "modify-existing",
"changeScope": {
  "preserve": ["页面标题栏", "原有列表区", "原有保存按钮"],
  "add": ["风险处置配置区"],
  "modify": ["基础配置区"],
  "remove": [],
  "placementNotes": ["风险处置配置区位于基础配置区之后、原有保存按钮之前"]
}
```

- `preserve`：本次需求不允许修改的存量区域，必须为非空数组。
- `add` / `modify` / `remove`：本次变更项，三者至少一项非空；`modify` 命中已有区块中的任一字段、操作或局部内容时，代表整个区块需要在线框中重绘。
- `placementNotes`：存在新增内容时必须为非空数组，写清新增内容相对原内容的前后、上下或所属区块关系。

**三处同源展示**：HTML 生成器使用同一份 `changeScope`，在“页面内容区块”开头展示变更边界，并在“页面级 AI Coding指导”的模板契约之后再次展示编码边界；不得分别手写两套范围。`codingGuide.implementationRules` 仍须包含固定声明：“本页为已有页面增量修改，只实现本次新增/修改项；未列入变更范围的结构、字段、交互、样式和数据逻辑保持原样。”

**线框口径**：

- 还原真实已有容器：页面、弹窗或抽屉外壳、标题/关闭入口、底部操作区及保存/确定/取消/关闭等关键按钮保持可见，现有 RULE-09/15/16/20/37/60 继续校验。
- 未修改区域：保留在真实相对位置，写 `【保留原有页面内容，不修改】`，可附区域名；不展开字段和内部控件，避免误授权重构。
- 新增区域：完整绘制，标 `【本次新增：<名称>】`；`changeScope.add` 中每个名称须在线框出现。
- 修改区域：整个受影响区块重新绘制，标 `【本次修改：<区块名>】`；`changeScope.modify` 中每个名称须在线框出现。只画一个孤立修改字段不合格。
- 位置关系：可拆成多个未变区占位，把新增/修改区插在真实位置；不得把所有未变内容合并成一个脱离实际位置的占位。机器校验保证有 `placementNotes`、标记和变更名称，最终相对位置由 HTML 确认点人工审阅。

**校验表**：

| errorCode | 级别 | 触发条件 |
|---|---|---|
| EXISTING_CHANGE_SCOPE_INVALID | error | `changeScope` 非对象；preserve 非空数组缺失；add/modify/remove 均为空或不是数组 |
| EXISTING_CHANGE_PLACEMENT_MISSING | error | add 非空但 placementNotes 为空或不是数组 |
| EXISTING_CHANGE_CODING_BOUNDARY_MISSING | error | `codingGuide.implementationRules` 缺少“已有页面增量修改 + 未列入范围保持原样”的明确边界 |
| EXISTING_CHANGE_WIREFRAME_MARKER_MISSING | error | 线框缺统一保留标记，或 add/modify 非空但缺对应新增/修改标记 |
| EXISTING_CHANGE_ITEM_NOT_DRAWN | error | add/modify 中声明的名称未在线框出现 |

**验收口径**：页面级 `acceptanceCriteria` 建议固定覆盖四项：保留区域无非需求改动；新增内容位于声明位置；修改区块与整块重绘一致；原有容器关键操作继续可用。校验器不尝试通过文本推断“整块是否真的重绘”或“相对位置是否视觉正确”，这两项由说明书确认与 Coding 后视觉回归负责。

### 11.42 视觉表达推导闭环（RULE-75）

**目的**：在页面结构与信息设计完成后，由 AI 根据实际业务内容自动推导视觉表达，避免概览区和丰富型详情页退化为描述列表、普通表格与同质化白卡片，同时避免用固定视觉模板反向约束尚未完成的信息设计。

**启用口径**：页面级或区块级声明 `visualDesign`，且至少一个目标 `mode=enhanced` 时启用。未声明视觉设计、全部目标为 `standard`、基础表格/表单/简单详情页面均不触发，不影响历史 JSON。

**页面级结构**：

```json
"visualDesign": {
  "scope": "section",
  "defaultMode": "standard",
  "targets": [
    {
      "sectionId": "overview",
      "mode": "enhanced",
      "reason": "概览区包含风险指标、处置进度和趋势，需要支持快速判断",
      "informationTraits": ["metric", "status", "trend", "priority"],
      "visualIntent": "让用户先理解风险规模、当前处置状态和变化趋势",
      "selectedExpression": ["指标卡组", "重点状态卡", "轻量趋势表达"],
      "dataMapping": [
        {"data": "事件总数", "expression": "总量指标卡", "purpose": "表达当前事件规模"},
        {"data": "高风险事件数", "expression": "重点状态卡", "purpose": "突出优先处置对象"},
        {"data": "近7天事件趋势", "expression": "轻量趋势表达", "purpose": "判断风险变化"}
      ],
      "visualTone": "清爽、蓝色主色、轻量渐变、重点明确",
      "implementationConstraints": [
        "复用现有卡片、状态和图表组件",
        "不改变下方表格结构和数据契约",
        "不新增没有数据来源的图表"
      ]
    }
  ]
}
```

**区块级简写**：也可直接在某个 `sections[]` 区块内写 `visualDesign`，字段与 target 相同，`sectionId` 可省略，生成器自动绑定当前区块。页面级结构适合统一查看全部增强目标，区块级简写适合只有一个局部增强区块的页面；同一目标不要两处重复声明。

**与既有契约的关系**：

- `overviewStyle` / `overviewMetrics` 继续负责 Common Design 概览区基础形态与指标契约，`visualDesign` 只负责 AI 在该基础上的视觉重点、组合、层级与联动推导；不能用 `visualDesign` 声明注册表以外的 `overviewStyle`。
- `wireframe` 继续负责容器、区块、位置、字段、状态和操作关系；增强目标在线框中画出步骤链、时间线、进度、指标卡、证据卡等结构痕迹即可，不绘制渐变、阴影和像素级样式。
- `codingGuide.visualImplementationRules` 在 enhanced 模式必填，说明增强区块、推荐表达、组件与主题 Token 复用、数据/状态/交互边界和视觉验收；标准模式不要求。
- `changeMode=modify-existing` 时，增强目标只能命中 `changeScope.add` / `modify`，不得命中 `preserve`。局部增强不授权修改相邻存量区域。

**校验项**：

| errorCode | severity | 判定 |
| --- | --- | --- |
| VISUAL_DESIGN_MODE_INVALID | error | mode/defaultMode 不是 standard 或 enhanced |
| VISUAL_DESIGN_TARGET_MISSING | error | enhanced 目标缺 sectionId；整页增强应用 page |
| VISUAL_DESIGN_TARGET_UNKNOWN | error | sectionId 未命中任何 section 的 id/title/type |
| VISUAL_DESIGN_CONTRACT_MISSING | error | 缺 reason、visualIntent、selectedExpression 或 dataMapping |
| VISUAL_DESIGN_TRAITS_MISSING | error | informationTraits 不是非空数组 |
| VISUAL_DESIGN_EXPRESSION_MISSING | error | selectedExpression 不是非空数组 |
| VISUAL_DESIGN_MAPPING_MISSING / INVALID | error | dataMapping 为空，或映射项缺 data/expression/purpose |
| VISUAL_DESIGN_CODING_RULES_MISSING | error | enhanced 页面缺 codingGuide.visualImplementationRules |
| VISUAL_DESIGN_PRESERVE_CONFLICT | error | 增强目标指向已有页面 preserve 区域 |
| VISUAL_DESIGN_TRAIT_UNRECOGNIZED | warning | 使用未登记信息特征词，提示人工确认，不限制新业务扩展 |

校验器只检查视觉推导是否有真实信息依据、目标是否落到区块、Coding 是否承接、边界是否安全；不强制具体颜色、渐变、阴影、圆角或固定组件，也不规定每种信息只能使用一种视觉手法。

### 11.43 单对象详情概览卡片结构还原闭环（RULE-76）

**目的**：避免详情抽屉和下钻详情页虽然保留了 `object-summary` / `object-info` 区域，却把 Common Design 已定义的单对象详情概览卡片降级成一行“对象摘要”，导致图标、信息层级和对象级操作位置在 AI Coding 时丢失。

**触发条件**：页面所选模板的注册表条目声明 `detailSummaryCard` 时启用。当前 Common Design 的下钻详情页与详情抽屉声明该契约；日志详情抽屉默认不声明，因此不触发。复用业务组件容器、`wireframeSharedWith` 从页面和 Product Design 模板 override 页面按既有规则跳过。`changeMode=modify-existing` 且 `changeScope.preserve` 明确包含“单对象详情概览卡片 / 对象摘要 / 对象概览卡片”时，按增量修改规则只画保留占位，不要求展开未修改的内部结构。

**区块级结构**：在对象摘要区块声明 `detailSummaryCard`，操作仍使用同区块 `actions` 作为唯一真值，避免卡片对象和操作表重复维护。

```json
{
  "id": "object-summary",
  "title": "对象摘要",
  "type": "object-summary",
  "detailSummaryCard": {
    "component": "IxCard",
    "sourceRef": "common-design/references/02-template/01-page-types.md#21-单对象详情概览卡片",
    "icon": {"field": "设备类型图标"},
    "title": {"field": "设备名称", "tags": ["风险等级", "处理状态"]},
    "supportingFields": ["设备类型", "所属分组", "地理位置"],
    "actionPlacement": "right"
  },
  "cardFields": [
    {"name": "设备名称"},
    {"name": "设备类型"},
    {"name": "所属分组"},
    {"name": "地理位置"}
  ],
  "actions": [
    {"name": "启用", "trigger": "链接文本按钮", "component": "IxButton", "feedback": "按业务规则更新状态", "source": "requirement"},
    {"name": "编辑", "trigger": "链接文本按钮", "component": "IxButton", "feedback": "打开编辑容器", "source": "requirement"},
    {"name": "更多", "trigger": "链接文本按钮", "component": "IxDropdown", "feedback": "展开其余对象操作", "source": "common-design", "sourceRef": "common-design/references/02-template/01-page-types.md#21-单对象详情概览卡片"}
  ]
}
```

字段约定：

- `component`：必须与模板注册表一致，Common Design 当前为 `IxCard`。
- `sourceRef`：必须指向已精读的详情概览卡片结构锚点；该引用仍受 RULE-43 的 `readLedger` 校验。
- `icon.field`：图标对应的业务字段或图标语义，不允许只写“有图标”。
- `title.field`：对象名称标题字段；可用 `title.tags` 声明标题后 1-2 个属性标签。
- `supportingFields`：第二行辅助信息字段，必须非空且不超过注册表 `maxSupportingFields`；Common Design 当前最多 6 项。
- `actionPlacement`：必须与注册表一致，Common Design 当前为 `right`。实际按钮定义只写在同区块 `actions`；确实没有任何对象级操作时，用 `detailSummaryCard.actionExemptReason` 明确说明只读原因，不得静默漏掉操作区。

**线框口径**：主线框与每个完整 Tab 变体都必须保留卡片内部结构；标题字段和至少一个辅助字段必须出现在不同文本行，右侧至少画出一个已声明操作。操作超过注册表 `maxVisibleActions` 时，线框必须出现“更多”收纳痕迹。

```text
┌──────────────────────────────────────────────────────────┐
│ [图标]  设备名称 AF-1000          [启用] [编辑] [更多▼] │
│         设备类型 AF  所属分组 广州办事处                │
│         地理位置 广东省/广州市/番禺区                   │
└──────────────────────────────────────────────────────────┘
```

**与既有规则的关系**：

- RULE-32/33 只验证对象摘要区域是否存在并画入线框；RULE-76 验证卡片内部是否还原。
- RULE-49 负责概览卡片与下方详情字段去重；RULE-76 负责这些字段在卡片内的角色和层级。
- RULE-50 负责区块 `actions` 的操作表完整性，RULE-58 负责与底部操作去重；RULE-76 负责操作是否位于卡片右侧并在线框可见。
- `visualDesign` 可以增强详情页其他信息表达，但不得覆盖、降级或重排该 Common Design 强结构资产。

**校验项**：

| errorCode | severity | 判定 |
| --- | --- | --- |
| DETAIL_SUMMARY_CARD_CONTRACT_MISSING | error | 模板声明卡片契约，但页面没有任何区块声明 `detailSummaryCard` |
| DETAIL_SUMMARY_CARD_COMPONENT_MISMATCH | error | `component` 与注册表不一致 |
| DETAIL_SUMMARY_CARD_SOURCE_MISSING | error | `sourceRef` 为空或没有章节锚点 |
| DETAIL_SUMMARY_CARD_ICON_MISSING | error | 缺 `icon.field` |
| DETAIL_SUMMARY_CARD_TITLE_MISSING | error | 缺 `title.field` |
| DETAIL_SUMMARY_CARD_SUPPORTING_MISSING | error | `supportingFields` 为空、含空项或超过模板上限 |
| DETAIL_SUMMARY_CARD_ACTIONS_MISSING | error | 同区块没有 `actions`，且未写 `actionExemptReason` |
| DETAIL_SUMMARY_CARD_ACTION_PLACEMENT_MISMATCH | error | `actionPlacement` 与注册表不一致，或线框中的操作没有位于对象名称标题右侧 |
| DETAIL_SUMMARY_CARD_NOT_DRAWN | error | 主线框或任一完整变体缺图标、标题、辅助信息或已声明操作痕迹 |
| DETAIL_SUMMARY_CARD_STRUCTURE_FLATTENED | error | 标题与辅助信息落在同一行，或仍使用单行“对象摘要：xxx”表达 |
| DETAIL_SUMMARY_CARD_MORE_MISSING | warning | 操作数超过模板可见上限，但线框没有“更多”收纳痕迹 |

### 11.44 需求项落位闭环（RULE-77）

声明 `requirementUnderstanding` 后必须同时声明非空 `requirementCoverage`。每条需求交付项登记 `{ id, requirement, surfaceType, deliveryMode, targetPageId, targetSectionId, existingPageIdentityRef, landingRefs, reason }`。第一阶段凡判断为需要修改的已有页面，无论是否为主需求页面，都必须先作为独立行进入页面总览；禁止只在页面总览表外以“关联页面”“非本次页面范围”“另需修改”等自由文本提及：

- `surfaceType`：`new-page / existing-page / existing-tab / existing-section / existing-component / entry-only`；
- `deliveryMode`：`new-page / modify-existing / entry-only / data-only / excluded`；
- 非 excluded 项必须绑定 `pages` 中存在的 `targetPageId`；Tab/区块/组件粒度还必须填写 `targetSectionId`，且目标页面设计对象中存在该标识；
- 每项必须有非空 `landingRefs`，excluded 必须有 reason；
- `modify-existing / data-only` 的目标页面必须声明 `changeMode=modify-existing`；需求语义明显指向已有页面或补充数据时，不得登记成 `new-page`。
- `modify-existing / data-only` 的目标页面必须同时出现在 `overview.pageOverview`；对应总览行必须填写完整 `navigationPath`、`changeMode=modify-existing`、与需求项一致的 `deliveryMode` 和非空 `changeSummary`。确实无需开发的事项只能使用 `excluded + reason`，不得写成“需要修改但不在范围内”。

缺清单、目标、落点、总览承接字段或枚举非法均以 `REQUIREMENT_COVERAGE_*` error 阻断 HTML。HTML 总览必须展示带上述四列的页面总览和需求项落位清单，作为后续 Coding 的需求核销入口。

### 11.45 既有页面身份契约（RULE-78）

页面 `changeMode=modify-existing` 或 `deliveryMode=data-only` 时，必须提供 `existingPageIdentity` 或 `existingPageIdentityRef`。身份对象必须把 `targetPageId` 绑定到当前 `page.id`，并包含可核验 `evidence`：

```json
{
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
  }
}
```

证据沿用 RULE-53 的强锚点口径：必须有导航路径、路由/菜单、标题或 Tab、代码实体和强命中依据；禁止 filename/dir。缺身份、引用不存在、目标 ID 不一致或证据不足，以 `EXISTING_PAGE_IDENTITY_*` error 阻断。Coding 阶段无法从代码定位该身份时必须阻塞，禁止创建同名新页面。

### 11.46 数据/状态-only 变更闭环（RULE-79）

`deliveryMode=data-only` 仅表示“复用既有 UI 结构，增加数据或状态呈现变体”。必须同时满足：

- `changeMode=modify-existing`，身份契约通过；
- `changeScope.preserve`、`dataVariants`、`placementNotes` 非空；
- `changeScope.add/modify/remove` 全空；
- 线框保留真实容器骨架和关键按钮，含 `【保留原有页面内容，不修改】` 与 `【数据/状态变体：…】`；
- Coding 指导明确只更新 Mock 数据、状态枚举、数据映射或已有组件条件分支，UI/结构/布局保持不变；
- pageItems 不得包含 `new-development`，不得新增 page-shell/navigation/toolbar/filter/table/form/drawer/modal/visual-section 等结构开发项。

违反上述约束以 `DATA_ONLY_*` error 阻断。RULE-74 对 data-only 不再要求 add/modify/remove 非空，也不要求新增/修改线框标记，改为核验 `dataVariants` 标记。

### 11.47 Design Skill 主题契约闭环（RULE-80）

**目的**：Theme 是页面组合和下游设计选择的上游约束，不能只在第一阶段对话中写“命中了某主题”，也不能在设计说明书中只保留一个 Product Design 引用。只要加载 Common Design 或匹配 Product Design，就必须把主题发现、来源解析、契约归一和页面/Coding落位完整写入 `demo-spec.json`，并在页面总览冻结前完成对账。

**启用条件**：`designContext.commonDesign.read=true` 或 `designContext.productDesign.matched=true` 时启用。每个已加载 Skill 都必须在 `themeResolution.catalogs` 中出现；Skill 无 Theme 能力时使用空 `themes` 并填写 `noThemeCapabilityReason`，不得省略该 Skill。未加载任何 Design Skill 时跳过。

**结构一：主题发现与来源解析**：

```json
{
  "themeResolution": {
    "status": "resolved",
    "catalogs": [
      {
        "skillId": "<skill-id>",
        "skillType": "common-design|product-design",
        "indexRef": "<Theme Index路径>#<目录锚点>",
        "themes": [
          {"themeId": "<稳定主题ID>", "name": "<主题名称>", "reference": "<主题正文路径>#<适用场景锚点>"}
        ],
        "noThemeCapabilityReason": "<仅themes为空时填写>"
      }
    ],
    "sweep": [
      {
        "skillId": "<skill-id>",
        "themeId": "<稳定主题ID>",
        "decision": "hit|not-hit|ambiguous",
        "reason": "<判断理由>",
        "evidenceRef": "<命中主题正文路径>#<适用场景锚点>",
        "disposition": "overridden",
        "overriddenBy": "<product-skill-id>:<product-theme-id>"
      }
    ],
    "effectiveThemes": [
      {
        "themeId": "<稳定主题ID>",
        "sourceSkillId": "<skill-id>",
        "sourceType": "common-design|product-design",
        "relation": "direct|inherit|extend|override",
        "contractRef": "<主题契约路径>#<输出契约锚点>"
      }
    ]
  }
}
```

- `catalogs` 必须完整抄录各 Skill 实际 Theme Index 的候选主题，不能按当前需求预先删减目录；`indexRef` 必须在 `readLedger` 锚点级命中 `status=read`。
- `sweep` 以 catalogs 为全集一一对应。`hit` 必须提供已精读 `evidenceRef`；`not-hit` 必须写理由；`ambiguous` 为阻塞状态，进入待确认问题并在消解后重新扫描，不能以 `status=resolved` 带过。
- 命中项必须进入 `effectiveThemes`，或在 Product Theme 明确 override 同层 Common Theme 时，于 Common sweep 条目登记 `disposition=overridden + overriddenBy`；`overriddenBy` 固定写 `<product-skill-id>:<product-theme-id>`，并且必须指向 `effectiveThemes` 中 `sourceType=product-design、relation=override` 的真实条目，禁止写不存在的覆盖者。`extend` 时两侧均进入有效主题；`inherit` 按 Design Skill Coverage 解析；禁止用“Product Design 优先”这种自由文本替代关系。
- `contractRef` 必须指向已精读的主题契约、输出契约或下游锁定章节。每个有效主题至少形成一条结构化契约。

**结构二：主题契约**：

```json
{
  "themeContracts": [
    {
      "contractId": "THEME-P01",
      "themeId": "<theme-id>",
      "sourceSkillId": "<skill-id>",
      "sourceType": "common-design|product-design",
      "sourceRef": "<主题契约路径>#<条款锚点>",
      "layer": "business-model|page-composition|template|pattern|feature|component|copy|interaction|state|data|visual",
      "strength": "locked|required|conditional|recommended|prohibited",
      "requirement": "<单条主题要求>",
      "condition": "<conditional时必填>",
      "conditionResult": "met|not-met",
      "disposition": "applied|adjusted|overridden|not-applicable",
      "landingRefs": ["P001#区块名称", "P01-C01"],
      "decisionSource": "theme|user|requirement",
      "reason": "<调整、覆盖或排除原因>",
      "prohibitedPatterns": ["<禁止短语>" ]
    }
  ]
}
```

- 每条契约只承载一个可判断、可落位的要求。`sourceRef` 必须在 `readLedger` 锚点级精读命中；`sourceSkillId + themeId` 必须对应有效主题。
- `locked` 表示 Design Skill 已锁定下游方案；`required` 表示必须落实；`conditional` 必须先记录条件和 `met/not-met`；`recommended` 可调整但必须保留理由；`prohibited` 必须从原文登记粒度明确的 `prohibitedPatterns`。主题原文为建议时不得擅自升级为 locked。
- `disposition=applied` 的 locked / required / recommended 及条件命中的 conditional 必须有有效 `landingRefs`。落点可指向存在页面、页面内可检索区块（`页面ID#区块`）或真实 Coding item ID；主题要求改变页面组合时必须在页面总览冻结前重算页面集合。
- 正常按主题执行时 `decisionSource` 可写 `theme` 或省略；locked / required 被 adjusted、overridden 或 not-applicable 时，必须有明确需求事实或用户确认（`decisionSource=requirement|user`）及原因；AI补齐、下游规范或 Coding 实现便利不能作为改写锁定契约的依据。
- Product Theme 的 `prescribed_downstream_contracts`、`locked: true`、条件项、禁止项和 `unresolved_items` 必须按原强度归一。Theme 已指定的 Template / Pattern / Feature / Component / Copy 不再由下游重新选择；只有 Theme 未指定或列入 `unresolved_items` 的事项才允许后续决策。

**Design Skill 配合边界**：Common Design / Product Design 无需强制新增固定 JSON 才能被本规则使用；只要 Theme Index、主题正文、Coverage 与契约章节可定位，prd-design-code 即从已精读原文归一。若 Design Skill 已提供稳定主题 ID、结构化输出契约、`prescribed_downstream_contracts`、`locked` 或 `unresolved_items`，必须优先原样承接，不能退化为 AI 自由总结。缺少结构化输出会增加歧义，但不构成跳过 Theme 的理由。

**HTML 展示与 Coding 读取顺序**：总览页在“页面总览表”之前固定展示“Design Skill 主题设计对账”，依次包含 Theme Sweep、最终有效主题、主题契约与设计/Coding落点。Coding Skill 的读取顺序固定为：`designContext.themeContracts` -> `overview.pageOverview` -> `requirementCoverage` -> 目标页面及 `codingGuide.pageItems`。locked 契约在 Coding 阶段不得重新选择或静默降级；真实代码无法承接时回流设计说明书。

**校验表**：

| errorCode | 级别 | 判定 |
| --- | --- | --- |
| THEME_RESOLUTION_MISSING / THEME_RESOLUTION_UNRESOLVED | error | 已加载 Design Skill 但缺统一解析，或仍含未解决状态 |
| THEME_CATALOG_INVALID | error | 已加载 Skill 缺目录快照，目录/主题条目非法，或空目录未说明原因 |
| THEME_SWEEP_INVALID / THEME_SWEEP_INCOMPLETE | error | 判定非法、重复、缺理由，或未覆盖目录全集 |
| THEME_EFFECTIVE_INVALID / THEME_EFFECTIVE_MISSING | error | 有效主题来源、关系或契约锚点非法；命中项既未生效也未明确被覆盖 |
| THEME_BASIS_UNREAD | error | Theme Index、命中正文、有效主题契约或单条契约依据未精读 |
| THEME_CONTRACT_MISSING / THEME_CONTRACT_INVALID | error | 有效主题无结构化契约，或契约字段、条件、强度、层级、处理结果非法 |
| THEME_CONTRACT_NOT_LANDED | error | 应执行契约缺有效页面、区块或 Coding 落点 |
| THEME_CONTRACT_DEVIATION_UNREASONED | error | 契约未按原方案执行但没有理由 |
| THEME_LOCKED_CONTRACT_CHANGED | error | locked/required 被改变但无用户确认或明确需求依据 |
| THEME_FORBIDDEN_PATTERN | error | 页面设计出现主题原文登记的禁止模式 |
