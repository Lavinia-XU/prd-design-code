import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

_TEMPLATE_REGISTRY_PATH = Path(__file__).resolve().parents[1] / "references" / "02-template-contracts" / "common-design-template-registry.json"
_TEMPLATE_REGISTRY = {}
try:
    _TEMPLATE_REGISTRY = json.loads(_TEMPLATE_REGISTRY_PATH.read_text(encoding="utf-8")).get("templates", {})
except Exception:
    _TEMPLATE_REGISTRY = {}


def esc(value):
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


def slug(value):
    text = str(value or "item").strip().lower()
    safe = []
    for ch in text:
        if ch.isalnum():
            safe.append(ch)
        else:
            safe.append("-")
    result = "".join(safe).strip("-")
    return result or "item"


def rich_value(value):
    if isinstance(value, list):
        return list_html(value)
    if isinstance(value, dict):
        return table_html([{"key": key, "value": item} for key, item in value.items()], [("key", "字段"), ("value", "内容")])
    return esc(value)


def list_html(items):
    if not items:
        return "<p class=\"muted\">暂无</p>"
    return "<ul>" + "".join(f"<li>{esc(item)}</li>" for item in items) + "</ul>"


FOOTER_BUTTON_LABELS = {
    "cancel": "取消",
    "confirm": "确定",
    "close": "关闭",
    "previous": "上一步",
    "next-or-complete": "下一步/完成",
}


def footer_button_label(button_id):
    return FOOTER_BUTTON_LABELS.get(str(button_id), str(button_id))


def table_html(rows, columns):
    if not rows:
        return "<p class=\"muted\">暂无</p>"
    thead = "<tr>" + "".join(f"<th>{esc(label)}</th>" for _, label in columns) + "</tr>"
    body = []
    for row in rows:
        # 单元格内换行渲染为 <br>（如 confirmMessage 主信息/辅助信息分行、"字段："多行内容）
        body.append("<tr>" + "".join(f"<td>{esc(row.get(key, '')).replace(chr(10), '<br>')}</td>" for key, _ in columns) + "</tr>")
    return f"<table><thead>{thead}</thead><tbody>{''.join(body)}</tbody></table>"


def render_tree(nodes):
    if not nodes:
        return "<p class=\"muted\">暂无导航结构</p>"
    parts = ["<ul>"]
    for node in nodes:
        if isinstance(node, dict):
            parts.append(f"<li>{esc(node.get('label', '未命名'))}")
            children = node.get("children") or []
            if children:
                parts.append(render_tree(children))
            parts.append("</li>")
        else:
            parts.append(f"<li>{esc(node)}</li>")
    parts.append("</ul>")
    return "".join(parts)


MODE_LABELS = {
    "reuse-framework": "复用框架",
    "component-reuse": "组件复用",
    "direct-reference": "直接引用",
    "new-development": "全新开发",
}
STATUS_LABELS = {"verified": "已验证", "pending": "待核验", "blocked": "阻塞", "na": "不适用"}


def _normalize_page_item(item):
    """兼容新旧两种开发项结构，统一为六列行数据。"""
    if not isinstance(item, dict):
        return {"id": "", "name": str(item), "mode": "", "mapping": "", "requirements": "", "acceptance": ""}
    if "developmentItem" in item or "developmentMode" in item or "developmentDescription" in item:
        return {
            "id": "",
            "name": item.get("developmentItem") or item.get("item") or item.get("label") or "",
            "mode": item.get("developmentMode") or item.get("mode") or item.get("way") or "",
            "mapping": "",
            "requirements": item.get("developmentDescription") or item.get("description") or item.get("detail") or "",
            "acceptance": "",
        }
    mode = item.get("mode") or ""
    status = item.get("mappingStatus") or ""
    target = item.get("target") or {}
    mapping_parts = []
    if item.get("mappingRef"):
        mapping_parts.append(item["mappingRef"])
    if status:
        mapping_parts.append(STATUS_LABELS.get(status, status))
    if target.get("path"):
        mapping_parts.append(target["path"])
    if target.get("export"):
        mapping_parts.append(target["export"])
    reqs = item.get("requirements") or []
    acc = item.get("acceptanceCriteria") or []
    return {
        "id": item.get("id") or "",
        "name": item.get("name") or item.get("scope") or "",
        "mode": MODE_LABELS.get(mode, mode),
        "mapping": "；".join(mapping_parts),
        "requirements": "；".join(reqs) if isinstance(reqs, list) else str(reqs or ""),
        "acceptance": "；".join(acc) if isinstance(acc, list) else str(acc or ""),
    }


def render_coding_summary(guide, mode="overview"):
    if not guide:
        guide = {}

    if mode == "page":
        rows = [_normalize_page_item(item) for item in (guide.get("pageItems") or [])]
        parts = []

        page_for_identity = guide.get("_page")
        if isinstance(page_for_identity, dict) and str(page_for_identity.get("deliveryMode") or "").strip().lower() == "data-only":
            parts.append('<div class="identity-boundary"><strong>数据/状态-only 编码限制</strong><p>只更新 Mock 数据、状态枚举、数据映射或已有组件条件分支；不得新增页面、路由、菜单、容器、工具栏、筛选、表格、表单或视觉区块，UI/结构/布局保持不变。</p></div>')

        ctx = guide.get("pageContext") or {}
        if ctx:
            ctx_lines = []
            for key, label in (("pageId", "页面ID"), ("pageType", "页面类型"), ("route", "路由"), ("codeAvailability", "代码可用状态"), ("visualBaselineRef", "视觉基线参考")):
                if ctx.get(key):
                    ctx_lines.append(f"{label}：{ctx[key]}")
            parts.append(f"<div><strong>页面实现前提</strong>{list_html(ctx_lines)}</div>")

        rules = guide.get("implementationRules") or []
        if rules:
            parts.append(f"<div><strong>页面实现规则</strong>{list_html(rules)}</div>")
        visual_rules = guide.get("visualImplementationRules") or []
        if visual_rules:
            parts.append(f"<div><strong>视觉实现规则</strong>{list_html(visual_rules)}</div>")

        if rows:
            cols = [("id", "编号"), ("name", "开发对象"), ("mode", "开发方式"), ("mapping", "复用与代码映射"), ("requirements", "实现要求"), ("acceptance", "完成判定")]
            parts.append(f"<div><strong>开发项编码指导表</strong>{table_html(rows, cols)}</div>")

        mc = guide.get("mockContract") or {}
        if mc:
            parts.append(f"<div><strong>Mock数据契约</strong>{list_html([f'{k}：{v}' for k, v in mc.items()])}</div>")
        sc = guide.get("stateContract") or {}
        if sc:
            parts.append(f"<div><strong>状态契约</strong>{list_html([f'{k}：{v}' for k, v in sc.items()])}</div>")
        acc = guide.get("acceptanceCriteria") or []
        if acc:
            parts.append(f"<div><strong>页面验收标准</strong>{list_html(acc)}</div>")
        oos = guide.get("outOfScope") or []
        if oos:
            parts.append(f"<div><strong>范围外事项</strong>{list_html(oos)}</div>")

        mock_data = guide.get("pageMockData") or []
        if mock_data:
            parts.append(f"<div><strong>页面级Mock数据要求</strong>{list_html(mock_data)}</div>")

        notes = guide.get("pageNotes") or []
        if notes:
            parts.append(f"<div><strong>页面级补充说明</strong>{list_html(notes)}</div>")

        coding_content = "".join(parts) if parts else '<p class="muted">暂无页面级Coding指导</p>'
        return f'<div class="stack">{coding_content}</div>'

    items = guide.get("overviewItems") or []
    rows = []
    for item in items:
        if isinstance(item, dict):
            rows.append({
                "outputItem": item.get("outputItem") or item.get("item") or item.get("label") or "",
                "description": item.get("description") or item.get("detail") or "",
            })
        else:
            rows.append({"outputItem": str(item), "description": ""})

    parts = []
    if rows:
        parts.append(f"<div><strong>总览AI Coding指导</strong>{table_html(rows, [('outputItem', '输出项'), ('description', '说明')])}</div>")

    mock_data = guide.get("overviewMockData") or []
    if mock_data:
        parts.append(f"<div><strong>全局Mock数据要求</strong>{list_html(mock_data)}</div>")

    notes = guide.get("overviewNotes") or []
    if notes:
        parts.append(f"<div><strong>全局编码约束</strong>{list_html(notes)}</div>")

    coding_content = "".join(parts) if parts else '<p class="muted">暂无总结性AI Coding指导</p>'
    return f'<div class="stack">{coding_content}</div>'


def markdown_table(rows, columns):
    if not rows:
        return "暂无"
    header = "| " + " | ".join(label for _, label in columns) + " |"
    divider = "| " + " | ".join("---" for _ in columns) + " |"
    lines = [header, divider]
    for row in rows:
        values = [str(row.get(key, "")).replace("|", "\\|").replace("\n", "<br>") for key, _ in columns]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def markdown_list(items):
    return "\n".join(f"- {item}" for item in items) if items else "- 暂无"


def markdown_visual_design(target, heading="视觉呈现"):
    if not isinstance(target, dict) or str(target.get("mode") or "").strip().lower() != "enhanced":
        return ""
    lines = [f"**{heading}（AI基于信息设计推导）**"]
    for key, label in (("reason", "设计理由"), ("visualIntent", "视觉目标"), ("visualTone", "视觉基调")):
        if target.get(key):
            lines.append(f"- {label}：{target.get(key)}")
    if target.get("informationTraits"):
        lines.append(f"- 信息特征：{'、'.join(str(x) for x in target.get('informationTraits'))}")
    if target.get("selectedExpression"):
        lines.append(f"- 推荐表达方式：{'、'.join(str(x) for x in target.get('selectedExpression'))}")
    mappings = []
    for item in target.get("dataMapping") or []:
        if isinstance(item, dict):
            mappings.append({"data": item.get("data", ""), "expression": item.get("expression", ""), "purpose": item.get("purpose", "")})
    if mappings:
        lines.extend(["", "| 业务数据 | 视觉表达 | 业务目的 |", "| --- | --- | --- |"])
        lines.extend(f"| {row['data']} | {row['expression']} | {row['purpose']} |" for row in mappings)
    if target.get("implementationConstraints"):
        lines.extend(["", "视觉实现边界：", markdown_list(target.get("implementationConstraints"))])
    return "\n".join(lines)


def markdown_coding_guide(guide, mode="overview"):
    guide = guide or {}
    if mode == "overview":
        rows = guide.get("overviewItems") or []
        normalized = []
        for item in rows:
            if isinstance(item, dict):
                normalized.append({"outputItem": item.get("outputItem") or item.get("item") or item.get("label") or "", "description": item.get("description") or item.get("detail") or ""})
            else:
                normalized.append({"outputItem": str(item), "description": ""})
        parts = ["### 总览 AI Coding指导", markdown_table(normalized, [("outputItem", "输出项"), ("description", "说明")])]
        if guide.get("overviewMockData"):
            parts.extend(["#### 全局Mock数据要求", markdown_list(guide.get("overviewMockData"))])
        if guide.get("overviewNotes"):
            parts.extend(["#### 全局编码约束", markdown_list(guide.get("overviewNotes"))])
        return "\n\n".join(parts)

    rows = guide.get("pageItems") or []
    normalized = [_normalize_page_item(item) for item in rows]
    parts = []
    ctx = guide.get("pageContext") or {}
    if ctx:
        ctx_lines = []
        for key, label in (("pageId", "页面ID"), ("pageType", "页面类型"), ("route", "路由"), ("codeAvailability", "代码可用状态"), ("visualBaselineRef", "视觉基线参考")):
            if ctx.get(key):
                ctx_lines.append(f"{label}：{ctx[key]}")
        parts.extend(["#### 页面实现前提", markdown_list(ctx_lines)])
    rules = guide.get("implementationRules") or []
    if rules:
        parts.extend(["#### 页面实现规则", markdown_list(rules)])
    visual_rules = guide.get("visualImplementationRules") or []
    if visual_rules:
        parts.extend(["#### 视觉实现规则", markdown_list(visual_rules)])
    parts.append("### 页面级 AI Coding指导")
    parts.append(markdown_table(normalized, [("id", "编号"), ("name", "开发对象"), ("mode", "开发方式"), ("mapping", "复用与代码映射"), ("requirements", "实现要求"), ("acceptance", "完成判定")]))
    mc = guide.get("mockContract") or {}
    if mc:
        parts.extend(["#### Mock数据契约", markdown_list([f"{k}：{v}" for k, v in mc.items()])])
    sc = guide.get("stateContract") or {}
    if sc:
        parts.extend(["#### 状态契约", markdown_list([f"{k}：{v}" for k, v in sc.items()])])
    acc = guide.get("acceptanceCriteria") or []
    if acc:
        parts.extend(["#### 页面验收标准", markdown_list(acc)])
    oos = guide.get("outOfScope") or []
    if oos:
        parts.extend(["#### 范围外事项", markdown_list(oos)])
    if guide.get("pageMockData"):
        parts.extend(["#### 页面级Mock数据要求", markdown_list(guide.get("pageMockData"))])
    if guide.get("pageNotes"):
        parts.extend(["#### 页面级补充说明", markdown_list(guide.get("pageNotes"))])
    return "\n\n".join(parts)


# 表单"组件类型"列推导：交互形态大类（人工易读——iDux 组件名对非开发读者不直观）。
# 属控件交互常识分类，非 Common Design 规范内容；显式 component 值优先，未收录英文组件留空（宁缺勿编）。
COMPONENT_TYPE_MAP = {
    "IxInput": "输入框",
    "IxTextArea": "文本域",
    "IxSelect": "下拉",
    "IxRadio": "单选框",
    "IxRadioGroup": "单选框",
    "IxCheckbox": "复选框",
    "IxCheckboxGroup": "复选框",
    "IxSwitch": "开关",
    "IxDatePicker": "日期选择器",
    "IxTimePicker": "时间选择器",
    "IxInputNumber": "数字输入框",
    "IxCascader": "级联选择",
    "IxTreeSelect": "树选择",
    "IxUpload": "上传",
    "IxRate": "评分",
    "IxSlider": "滑块",
    "IxColorPicker": "颜色选择器",
    "IxTransfer": "穿梭框",
    "IxAutoComplete": "自动补全输入框",
}


def normalize_component_rows(rows):
    normalized = []
    for row in rows or []:
        if not isinstance(row, dict):
            normalized.append(row)
            continue
        item = dict(row)
        if not item.get("iduxComponent"):
            item["iduxComponent"] = item.get("componentName") or item.get("idux") or item.get("idux_component") or ""
        # 表单"组件类型"列（交互形态大类）：显式 component 优先；为空时按 iDux 组件基础名推导
        # （IxInput->输入框）；未收录组件（如 PD 业务封装中文名"人员选择器"）以组件名展示，英文未收录留空
        comp_type = str(item.get("component") or "").strip()
        if not comp_type:
            comp_raw = str(item.get("iduxComponent") or "").strip()
            comp_base = re.split(r"[\s（(]", comp_raw)[0] if comp_raw else ""
            comp_type = COMPONENT_TYPE_MAP.get(comp_base, "")
            if not comp_type and re.search(r"[\u4e00-\u9fff]", comp_base):
                comp_type = comp_base
        if comp_type:
            item["component"] = comp_type
        form = str(item.get("iduxComponentForm") or "").strip()
        variant_id = str(item.get("iduxComponentVariantId") or "").strip()
        if form:
            base = str(item.get("iduxComponent") or "").strip()
            # 样式变体编号（Common Design / Product Design 组件映射表登记，如 IxTag 深色标签 -> IxTag_Filled）
            # 不再括号拼接，由"组件编号"独立列展示（有编号写编号，无编号留空；本 Skill 只做信息展示，禁止编造）
            item["iduxComponent"] = f"{base}（{form}）" if base else form
        # 表格列属性聚合（RULE-72：CD/PD 表格规范明确要求的顺序/显隐/固定，仅声明时展示，未要求留空）
        attrs = []
        order_v = item.get("order")
        if order_v is not None and str(order_v).strip():
            attrs.append(f"顺序 {order_v}")
        visible = str(item.get("columnVisible") or "").strip().lower()
        if visible == "show":
            attrs.append("默认显示")
        elif visible == "hidden":
            attrs.append("默认隐藏")
        fixed = str(item.get("columnFixed") or "").strip().lower()
        if fixed == "left":
            attrs.append("固定列首")
        elif fixed == "right":
            attrs.append("固定列尾")
        if attrs:
            item["columnAttrs"] = " · ".join(attrs)
        normalized.append(item)
    return normalized


# 按钮/可点击操作表列定义（RULE-50）：操作 | 触发方式 | 使用组件 | 文案或字段 | Demo反馈 | 来源
ACTION_COLUMNS = [
    ("name", "操作"),
    ("trigger", "触发方式"),
    ("component", "使用组件"),
    ("content", "文案或字段"),
    ("feedback", "Demo反馈"),
    ("source", "来源"),
]



def _variant_coverage(data):
    """统计样式变体编号覆盖率：对声明了 iduxComponentForm 的字段，iduxComponentVariantId 填写情况。

    收口标准不是"校验器绿"而是"字段契约逐项落位"——变体编号漏填在校验器侧只能启发式发现，
    生成侧输出覆盖率让 AI 与用户在确认点直接看到缺口。
    """
    declared = filled = 0
    missing = []
    for page in data.get("pages", []):
        pid = str(page.get("id") or "")
        for section in page.get("sections", []) or []:
            for key in ("tableFields", "formFields", "filterFields", "fields", "cardFields"):
                for field in section.get(key, []) or []:
                    if not isinstance(field, dict):
                        continue
                    if not str(field.get("iduxComponentForm") or "").strip():
                        continue
                    declared += 1
                    if str(field.get("iduxComponentVariantId") or "").strip():
                        filled += 1
                    else:
                        missing.append(f"{pid}#{field.get('name', '')}")
    return {"declared": declared, "filled": filled, "missing": missing, "coverage": f"{filled}/{declared}" if declared else "n/a"}


def normalize_action_rows(actions):
    """将区块 actions 归一化为表格行；兼容旧的字符串写法（"操作：行为"）。"""
    rows = []
    for item in actions or []:
        if isinstance(item, dict):
            row = dict(item)
            text = str(row.get("text") or row.get("copy") or "").strip()
            fields = row.get("fields")
            if isinstance(fields, (list, tuple)):
                fields = "；".join(str(f) for f in fields)
            fields = str(fields or "").strip()
            content = text
            if fields:
                content = f"{text}\n字段：{fields}".strip() if text else f"字段：{fields}"
            if not content:
                content = str(row.get("content") or row.get("rules") or "").strip()
            # confirmMessage 两段式结构（RULE-50）：主信息/辅助信息分行区分展示，
            # 对应 Common Design 提示组件的主辅信息展示契约
            confirm_msg = row.get("confirmMessage")
            if isinstance(confirm_msg, dict):
                c_parts = []
                primary = str(confirm_msg.get("primary") or "").strip()
                secondary = str(confirm_msg.get("secondary") or "").strip()
                if primary:
                    c_parts.append(f"主信息：{primary}")
                if secondary:
                    c_parts.append(f"辅助信息：{secondary}")
                if c_parts:
                    content = "\n".join(c_parts)
            row["content"] = content
            row.setdefault("name", row.get("action") or row.get("label") or "")
            row.setdefault("trigger", row.get("confirmType") or row.get("mode") or "")
            row.setdefault("component", row.get("iduxComponent") or row.get("componentName") or "")
            row.setdefault("feedback", row.get("demoFeedback") or row.get("result") or "")
            row.setdefault("source", row.get("designSource") or "")
            rows.append(row)
        else:
            text = str(item)
            name, content = text, ""
            for sep in ("：", ":"):
                if sep in text:
                    name, content = text.split(sep, 1)
                    break
            rows.append({"name": name.strip(), "trigger": "", "component": "", "content": content.strip(), "feedback": "", "source": ""})
    return rows


def markdown_restore_requirement(restore):
    if isinstance(restore, dict):
        parts = []
        description = restore.get("description") or restore.get("requirement") or ""
        if description:
            parts.append(str(description))
        components = normalize_component_rows(restore.get("components") or restore.get("componentMapping") or [])
        if components:
            parts.append(markdown_table(components, [("area", "页面骨架区域"), ("iduxComponent", "组件名称"), ("iduxComponentVariantId", "组件编号"), ("source", "组件来源"), ("usage", "还原要求")]))
        return "\n\n".join(parts)
    if isinstance(restore, list):
        return markdown_list(restore)
    return str(restore)


def markdown_template_contract(page):
    template_contract = page.get("templateContract") or {}
    wireframe_data = page.get("wireframe") or page.get("asciiWireframe") or {}
    if not isinstance(wireframe_data, dict):
        wireframe_data = {}
    template_id = str(template_contract.get("templateId") or wireframe_data.get("templateId") or "").strip()
    if not template_id:
        return ""
    navigation_type = str(template_contract.get("navigationType") or wireframe_data.get("navigationType") or "").strip()
    template_source = str(template_contract.get("templateSource") or wireframe_data.get("layoutSource") or "").strip()
    template = _TEMPLATE_REGISTRY.get(template_id, {})
    lines = ["#### 模板契约"]
    base = f"（custom，base：{template_contract.get('baseTemplateId', '')}）" if template_id == "custom" else ""
    lines.append(f"- templateId：{template_id}{base}；navigationType：{navigation_type or '-'}")
    if template_source:
        lines.append(f"- templateSource：{template_source}")
    required = template_contract.get("requiredRegions") or template.get("requiredRegions") or []
    if required:
        lines.append(f"- 模板必需区域：{'、'.join(required)}")
    region_order = template_contract.get("regionOrder") or []
    if region_order:
        lines.append(f"- 区域顺序：{'、'.join(region_order)}")
    footer_contract = template.get("footer") or {}
    if footer_contract:
        align = footer_contract.get("alignment") or "-"
        footer_note = f"- 底部操作契约：对齐方式：{align}（{'必填' if footer_contract.get('required') else '可选'}）"
        button_order = footer_contract.get("buttonOrder") or []
        if button_order:
            footer_note += f"；按钮顺序：{'、'.join(footer_button_label(b) for b in button_order)}"
        lines.append(footer_note)
    return "\n".join(lines)


EXISTING_CHANGE_STATEMENT = "本页为已有页面增量修改，只实现本次新增/修改项；未列入变更范围的结构、字段、交互、样式和数据逻辑保持原样。"


def _existing_change_scope(page):
    if str(page.get("changeMode") or "").strip() != "modify-existing":
        return None
    scope = page.get("changeScope")
    return scope if isinstance(scope, dict) else {}


def _scope_values(scope, key):
    value = scope.get(key) or []
    if not isinstance(value, list):
        return []
    return [str(item).strip() for item in value if str(item).strip()]


def _requirement_coverage(data):
    """读取需求项落位清单，位置兼容校验器的迁移口径。"""
    if isinstance(data.get("requirementCoverage"), list):
        return data.get("requirementCoverage")
    model = data.get("requirementUnderstanding")
    if isinstance(model, dict) and isinstance(model.get("requirementCoverage"), list):
        return model.get("requirementCoverage")
    context = data.get("designContext")
    if isinstance(context, dict) and isinstance(context.get("requirementCoverage"), list):
        return context.get("requirementCoverage")
    return []


REQUIREMENT_COVERAGE_COLUMNS = [
    ("id", "需求项"),
    ("requirement", "需求语义"),
    ("surfaceType", "目标表面"),
    ("deliveryMode", "交付方式"),
    ("targetPageId", "目标页面"),
    ("targetSectionId", "目标区块/组件"),
    ("existingPageIdentityRef", "既有页面身份"),
    ("landingRefs", "设计落点"),
    ("reason", "落位理由"),
]


def _coverage_rows(data):
    rows = []
    for item in _requirement_coverage(data):
        if not isinstance(item, dict):
            continue
        row = dict(item)
        for key in ("landingRefs", "taskRefs"):
            if isinstance(row.get(key), list):
                row[key] = "；".join(str(value) for value in row[key])
        rows.append(row)
    return rows


def render_requirement_coverage(data):
    rows = _coverage_rows(data)
    if not rows:
        return ""
    return f'''<div class="card"><h2>需求项落位清单</h2>
      <p class="muted">每条需求交付项必须绑定目标表面、交付方式和页面/区块落点。Coding 阶段以此清单判断新增页面、已有页面增量和仅数据状态变体。</p>
      {table_html(rows, REQUIREMENT_COVERAGE_COLUMNS)}
      </div>'''


def markdown_requirement_coverage(data):
    rows = _coverage_rows(data)
    if not rows:
        return ""
    return "### 需求项落位清单\n\n" + markdown_table(rows, REQUIREMENT_COVERAGE_COLUMNS) + "\n\n" + (
        "Coding 阶段必须先读取本清单：`data-only` 只允许在既有页面中增加数据/状态变体，"
        "`modify-existing` 必须绑定既有页面身份，不能把已有页面重新创建为新页面。"
    )


def _theme_design_context(data):
    context = data.get("designContext")
    context = context if isinstance(context, dict) else {}
    resolution = context.get("themeResolution")
    resolution = resolution if isinstance(resolution, dict) else {}
    contracts = context.get("themeContracts")
    contracts = contracts if isinstance(contracts, list) else []
    return resolution, contracts


def _theme_display_rows(data):
    resolution, contracts = _theme_design_context(data)
    catalog_types = {}
    empty_catalog_rows = []
    for catalog in resolution.get("catalogs") or []:
        if isinstance(catalog, dict):
            skill_id = str(catalog.get("skillId") or "")
            skill_type = str(catalog.get("skillType") or "")
            catalog_types[skill_id] = skill_type
            themes = catalog.get("themes") if isinstance(catalog.get("themes"), list) else []
            if not themes:
                empty_catalog_rows.append({
                    "source": f"{skill_id} ({skill_type})".strip(),
                    "themeId": "-",
                    "decision": "not-applicable",
                    "reason": catalog.get("noThemeCapabilityReason", ""),
                    "evidenceRef": catalog.get("indexRef", ""),
                    "resolution": "无 Theme 能力",
                })
    sweep_rows = list(empty_catalog_rows)
    for item in resolution.get("sweep") or []:
        if not isinstance(item, dict):
            continue
        skill_id = str(item.get("skillId") or "")
        sweep_rows.append({
            "source": f"{skill_id} ({catalog_types.get(skill_id, '')})".strip(),
            "themeId": item.get("themeId", ""),
            "decision": item.get("decision", ""),
            "reason": item.get("reason", ""),
            "evidenceRef": item.get("evidenceRef", ""),
            "resolution": (f"overridden by {item.get('overriddenBy')}"
                           if item.get("disposition") == "overridden" else item.get("disposition", "")),
        })
    effective_rows = []
    for item in resolution.get("effectiveThemes") or []:
        if not isinstance(item, dict):
            continue
        effective_rows.append({
            "source": f"{item.get('sourceSkillId', '')} ({item.get('sourceType', '')})",
            "themeId": item.get("themeId", ""),
            "relation": item.get("relation", ""),
            "contractRef": item.get("contractRef", ""),
        })
    contract_rows = []
    for item in contracts:
        if not isinstance(item, dict):
            continue
        condition = str(item.get("condition") or "")
        if item.get("conditionResult"):
            condition = f"{condition} -> {item.get('conditionResult')}" if condition else str(item.get("conditionResult"))
        contract_rows.append({
            "contractId": item.get("contractId", ""),
            "source": f"{item.get('sourceSkillId', '')} / {item.get('themeId', '')}",
            "layer": item.get("layer", ""),
            "strength": item.get("strength", ""),
            "requirement": item.get("requirement", ""),
            "condition": condition,
            "disposition": item.get("disposition", ""),
            "landingRefs": "；".join(str(value) for value in (item.get("landingRefs") or [])),
            "reason": item.get("reason", ""),
            "sourceRef": item.get("sourceRef", ""),
        })
    return resolution, sweep_rows, effective_rows, contract_rows


THEME_SWEEP_COLUMNS = [
    ("source", "Design Skill"), ("themeId", "主题"), ("decision", "命中判断"),
    ("reason", "判断理由"), ("resolution", "来源解析"), ("evidenceRef", "主题依据"),
]
THEME_EFFECTIVE_COLUMNS = [
    ("source", "最终来源"), ("themeId", "有效主题"), ("relation", "关系"), ("contractRef", "契约依据"),
]
THEME_CONTRACT_COLUMNS = [
    ("contractId", "契约ID"), ("source", "来源主题"), ("layer", "约束层级"),
    ("strength", "强度"), ("requirement", "主题要求"), ("condition", "适用条件"),
    ("disposition", "处理结果"), ("landingRefs", "设计/Coding落点"),
    ("reason", "调整或排除原因"), ("sourceRef", "原文依据"),
]


def render_theme_resolution(data):
    resolution, sweep_rows, effective_rows, contract_rows = _theme_display_rows(data)
    if not resolution:
        return ""
    return f'''<div class="card"><h2>Design Skill 主题设计对账</h2>
      <p class="muted">先按已加载的 Common Design / Product Design 主题目录逐项判断，再按 inherit / extend / override 得出有效主题。locked / required / conditional / prohibited 契约是页面设计和 Coding 的强制输入。</p>
      <h3>主题扫描</h3>{table_html(sweep_rows, THEME_SWEEP_COLUMNS)}
      <h3>最终有效主题</h3>{table_html(effective_rows, THEME_EFFECTIVE_COLUMNS)}
      <h3>主题契约与落点</h3>{table_html(contract_rows, THEME_CONTRACT_COLUMNS)}
      </div>'''


def markdown_theme_resolution(data):
    resolution, sweep_rows, effective_rows, contract_rows = _theme_display_rows(data)
    if not resolution:
        return ""
    return "\n\n".join([
        "### Design Skill 主题设计对账",
        "主题契约是页面总览、逐页设计和 Coding 的上游约束；`locked` 事项不得在下游重新选型。",
        "#### 主题扫描\n\n" + markdown_table(sweep_rows, THEME_SWEEP_COLUMNS),
        "#### 最终有效主题\n\n" + markdown_table(effective_rows, THEME_EFFECTIVE_COLUMNS),
        "#### 主题契约与落点\n\n" + markdown_table(contract_rows, THEME_CONTRACT_COLUMNS),
    ])


def _existing_page_identity(page):
    identity = page.get("existingPageIdentity")
    if isinstance(identity, dict):
        return identity
    ref = str(page.get("existingPageIdentityRef") or "").strip()
    if ref:
        return {"existingPageIdentityRef": ref}
    return {}


def render_existing_page_identity(page):
    if str(page.get("changeMode") or "").strip() != "modify-existing" and str(page.get("deliveryMode") or "").strip().lower() != "data-only":
        return ""
    identity = _existing_page_identity(page)
    if not identity:
        return '<div class="identity-boundary"><strong>既有页面身份</strong><p class="wireframe-warning">缺失：Coding 前必须先在 Demo 代码中定位并核验页面身份。</p></div>'
    evidence = identity.get("evidence") if isinstance(identity.get("evidence"), dict) else identity
    rows = [{
        "targetPageId": identity.get("targetPageId") or identity.get("pageId") or page.get("id", ""),
        "identityRef": identity.get("existingPageIdentityRef") or page.get("existingPageIdentityRef", ""),
        "navPath": " / ".join(str(x) for x in (evidence.get("navPath") or [])) if isinstance(evidence, dict) else "",
        "route": (evidence.get("route") or evidence.get("menu") or evidence.get("menuPath") or "") if isinstance(evidence, dict) else "",
        "title": evidence.get("title", "") if isinstance(evidence, dict) else "",
        "codeRefs": "；".join(str(x) for x in (evidence.get("codeRefs") or [])) if isinstance(evidence, dict) else "",
        "matchedBy": "、".join(str(x) for x in (evidence.get("matchedBy") or [])) if isinstance(evidence, dict) else "",
    }]
    cols = [("targetPageId", "目标页面ID"), ("identityRef", "身份引用"), ("navPath", "导航路径"), ("route", "路由/菜单"), ("title", "标题"), ("codeRefs", "代码证据"), ("matchedBy", "命中依据")]
    return '<div class="identity-boundary"><strong>既有页面身份（先定位再编码）</strong>' + table_html(rows, cols) + '</div>'


def markdown_existing_page_identity(page):
    if str(page.get("changeMode") or "").strip() != "modify-existing" and str(page.get("deliveryMode") or "").strip().lower() != "data-only":
        return ""
    identity = _existing_page_identity(page)
    if not identity:
        return "### 既有页面身份（先定位再编码）\n\n> 缺失：必须先在 Demo 代码中定位并核验页面身份，不能创建同名新页面。"
    evidence = identity.get("evidence") if isinstance(identity.get("evidence"), dict) else identity
    row = {
        "targetPageId": identity.get("targetPageId") or identity.get("pageId") or page.get("id", ""),
        "identityRef": identity.get("existingPageIdentityRef") or page.get("existingPageIdentityRef", ""),
        "navPath": " / ".join(str(x) for x in (evidence.get("navPath") or [])) if isinstance(evidence, dict) else "",
        "route": (evidence.get("route") or evidence.get("menu") or evidence.get("menuPath") or "") if isinstance(evidence, dict) else "",
        "title": evidence.get("title", "") if isinstance(evidence, dict) else "",
        "codeRefs": "；".join(str(x) for x in (evidence.get("codeRefs") or [])) if isinstance(evidence, dict) else "",
        "matchedBy": "、".join(str(x) for x in (evidence.get("matchedBy") or [])) if isinstance(evidence, dict) else "",
    }
    return "### 既有页面身份（先定位再编码）\n\n" + markdown_table([row], [("targetPageId", "目标页面ID"), ("identityRef", "身份引用"), ("navPath", "导航路径"), ("route", "路由/菜单"), ("title", "标题"), ("codeRefs", "代码证据"), ("matchedBy", "命中依据")])


def markdown_existing_change_boundary(page, coding=False):
    scope = _existing_change_scope(page)
    if scope is None:
        return ""
    title = "#### 已有页面增量修改编码边界" if coding else "#### 已有页面增量修改边界"
    lines = [title]
    if not coding:
        if str(page.get("deliveryMode") or "").strip().lower() == "data-only":
            lines.append("本页为已有页面数据/状态变体，仅增加数据、状态枚举、数据映射或已有组件条件分支；UI/结构/布局保持不变。")
        else:
            lines.append(EXISTING_CHANGE_STATEMENT)
    if page.get("deliveryMode"):
        lines.append(f"- 交付方式：{page.get('deliveryMode')}")
    for key, label in (("preserve", "保留不改"), ("add", "本次新增"), ("modify", "本次修改"),
                       ("remove", "本次删除"), ("dataVariants", "数据/状态变体"), ("placementNotes", "位置关系")):
        values = _scope_values(scope, key)
        if values:
            lines.append(f"- {label}：{'；'.join(values)}")
    return "\n".join(lines)


def markdown_page(page, inherited_nav=None):
    nav = page_navigation(page, inherited_nav)
    lines = [f"## {page_label(page)}", "", f"- 页面目标：{page.get('purpose', '')}", f"- 页面类型：{page.get('type', '')}", f"- 页面布局：{page.get('layout', '')}", "", "### 导航位置", markdown_table([nav], [("primary", "一级导航"), ("secondary", "二级导航"), ("tertiary", "三级导航"), ("tab", "Tab页面")])]
    identity_md = markdown_existing_page_identity(page)
    if identity_md:
        lines.extend(["", identity_md])
    page_visual_target = next((item for item in _visual_design_targets(page)
                               if str(item.get("sectionId") or "").strip().lower() == "page"
                               and str(item.get("mode") or "").strip().lower() == "enhanced"), None)
    if page_visual_target:
        lines.extend(["", "### 页面视觉模式", "局部区块或整页视觉增强由 AI 在信息设计完成后推导；结构、字段、状态和操作仍以页面模板及区块说明为准。", markdown_visual_design(page_visual_target, "整页视觉呈现")])
    restore = page.get("restoreRequirement") or page.get("pageTypeRestoreRequirement")
    if restore:
        lines.extend(["", "### 页面类型还原要求", markdown_restore_requirement(restore)])
    wireframe = page.get("wireframe") or page.get("asciiWireframe")
    if isinstance(wireframe, dict):
        wireframe = wireframe.get("ascii") or wireframe.get("text") or ""
    if page.get("wireframeSharedWith"):
        shared_diff = str(page.get("wireframeDiff") or "").strip()
        lines.extend(["", "### Wireframe / ASCII 线框图（共用）",
                      f"本页面与 {page.get('wireframeSharedWith')} 共用同一线框图（UI 完全一致），布局以主页面线框图为准。",
                      f"与本页差异：{shared_diff}" if shared_diff else "与本页差异：未描述（请补充 wireframeDiff）。"])
    elif wireframe:
        lines.extend(["", "### Wireframe / ASCII 线框图", "```text", str(wireframe), "```"])
    lines.extend(["", "### 页面内容区块"])
    change_boundary = markdown_existing_change_boundary(page)
    if change_boundary:
        lines.extend([change_boundary, ""])
    for index, block in enumerate(page.get("sections", [])):
        lines.extend([f"#### {block.get('title', '未命名区块')}", str(block.get('description', ''))])
        summary_card_md = markdown_detail_summary_card(block)
        if summary_card_md:
            lines.extend(["", summary_card_md])
        block_visual_target = _visual_target_for_block(page, block, index)
        visual_md = markdown_visual_design(block_visual_target)
        if visual_md:
            lines.extend(["", visual_md])
        for key, label in [("toolbar", "工具栏/筛选搜索"), ("displayRules", "展示形式与取值范围"), ("interactionNotes", "交互、反馈与状态说明"), ("validationRules", "校验、联动与边界状态")]:
            if block.get(key):
                lines.extend([f"**{label}**", markdown_list(block.get(key))])
        if block.get("actions"):
            lines.extend(["**按钮/可点击操作**", markdown_table(normalize_action_rows(block.get("actions")), ACTION_COLUMNS)])
        if block.get("rowActions"):
            lines.extend(["**行内操作（操作列）**", markdown_table(normalize_action_rows(block.get("rowActions")), ACTION_COLUMNS)])
        if block.get("filterComponent") or block.get("filterComponentDescription"):
            lines.extend(["**筛选区组件说明**", markdown_list([item for item in [block.get("filterComponent"), block.get("filterComponentDescription")] if item])])
        if block.get("filterFields"):
            lines.extend(["**筛选字段**", markdown_table(block.get("filterFields"), [("name", "字段名称"), ("component", "组件/筛选方式"), ("mode", "匹配方式"), ("options", "选项范围"), ("default", "默认值"), ("description", "说明")])])
        if block.get("tableFields") or block.get("columns"):
            lines.extend(["**表格字段**", markdown_table(normalize_component_rows(block.get("tableFields") or block.get("columns")), [("name", "字段名称"), ("display", "展示形式"), ("iduxComponent", "组件名称"), ("iduxComponentVariantId", "组件编号"), ("columnAttrs", "列属性"), ("description", "说明")])])
        if block.get("formFields"):
            lines.extend(["**表单字段**", markdown_table(normalize_component_rows(block.get("formFields")), [("name", "字段名称"), ("component", "组件类型"), ("iduxComponent", "iDux组件名称"), ("iduxComponentVariantId", "组件编号"), ("required", "必填"), ("default", "默认值"), ("rules", "选项/规则"), ("tips", "提示信息或联动关系")])])
    lines.extend(["", "### 底部操作", markdown_list(page.get("footerActions", []))])
    contract_md = markdown_template_contract(page)
    if contract_md:
        lines.extend(["", contract_md])
    coding_boundary = markdown_existing_change_boundary(page, coding=True)
    if coding_boundary:
        lines.extend(["", coding_boundary])
    lines.extend(["", markdown_coding_guide(page.get("codingGuide", {}), mode="page")])
    return "\n\n".join(lines)


def render_markdown_source(data, pages):
    overview = data.get("overview", {})
    page_cols = [("module", "业务模块"), ("id", "页面ID"), ("name", "页面名称"), ("type", "页面类型"), ("navigationPath", "导航路径"), ("changeMode", "变更方式"), ("deliveryMode", "交付方式"), ("changeSummary", "本次修改"), ("purpose", "页面用途"), ("entry", "入口方式"), ("interaction", "关键交互"), ("designSource", "设计来源"), ("codingMode", "编码方式")]
    theme_md = markdown_theme_resolution(data)
    coverage_md = markdown_requirement_coverage(data)
    sections = [("overview", f"# {data.get('title', '需求设计说明书')}\n\n## 概览\n\n### 需求概括\n{overview.get('summary', '')}\n\n{theme_md}\n\n### 页面总览表\n{markdown_table(overview.get('pageOverview', []), page_cols)}\n\n{coverage_md}\n\n{markdown_coding_guide(data.get('codingGuide', {}), mode='overview')}")]
    for page, inherited_nav in pages:
        base = "page-" + slug(page.get("id", ""))
        sections.append((base, markdown_page(page, inherited_nav)))
    return "".join(f'<section class="markdown-section" id="source-{esc(base)}"><pre class="markdown-source">{esc(text)}</pre></section>' for base, text in sections)


def render_preview_content(data, pages, validation_info=None):
    validation_info = validation_info or {}
    banner = ""
    status = validation_info.get("status", "unknown")
    if status != "passed":
        if validation_info.get("legacy"):
            banner = "<div class=\"validation-banner\" style=\"background:#fff8e1;border:1px solid #b45309;padding:8px 12px;margin-bottom:12px;border-radius:4px;\"><strong>校验未通过</strong> — 本说明书使用旧版自由文本线框，未完成模板契约校验，不得作为 Coding 基线，需修正后再编码。</div>"
        else:
            banner = "<div class=\"validation-banner\" style=\"background:#fdecea;border:1px solid #c62828;padding:8px 12px;margin-bottom:12px;border-radius:4px;\"><strong>校验未通过</strong> — 说明书未通过校验，需修正后再编码。</div>"
    return banner + render_overview(data) + "\n" + "\n".join(render_page(page, inherited_nav) for page, inherited_nav in pages)


def build_view(content):
    return f'<div class="view">{content}</div>'


def render_entry_points(data):
    """需求入口清单（RULE-52）：PRD 点名入口的宿主落位信息写入 HTML 设计说明书，
    防止编码阶段遗漏"宿主页面哪里加什么入口、点击打开什么容器"。"""
    entries = data.get("requirementEntryPoints") or []
    if not isinstance(entries, list) or not entries:
        return ""
    hosts = {str((h or {}).get("id") or "").strip(): (h or {})
             for h in (data.get("entryHosts") or []) if isinstance(h, dict)}
    host_cols = [("host", "宿主页面"), ("hostScope", "宿主范围"), ("location", "宿主位置"),
                 ("trigger", "触发元素"), ("container", "打开容器"), ("source", "来源"),
                 ("landingNote", "宿主落位说明 / 编码要求")]
    rows = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        scope = str(entry.get("hostScope") or "").strip()
        host_key = str(entry.get("host") or "").strip()
        landing = ""
        if scope == "out-of-scope" and host_key in hosts:
            landing = str(hosts[host_key].get("wireframe") or "").strip()
        rows.append({
            "host": str(entry.get("host") or ""),
            "hostScope": scope or "-",
            "location": str(entry.get("location") or ""),
            "trigger": str(entry.get("trigger") or ""),
            "container": str(entry.get("container") or ""),
            "source": str(entry.get("source") or ""),
            "landingNote": landing or "见宿主页面线框图与区块说明",
        })
    return f"""
      <div class="card"><h2>需求入口清单（宿主落位）</h2>
      <p class="muted">PRD 点名的入口挂载点及其宿主落位：编码阶段按此在宿主页面指定位置添加入口，不得遗漏范围外宿主。</p>
      {table_html(rows, host_cols)}
      </div>
    """


def render_overview(data):
    overview = data.get("overview", {})
    page_cols = [("module", "业务模块"), ("id", "页面ID"), ("name", "页面名称"), ("type", "页面类型"), ("navigationPath", "导航路径"), ("changeMode", "变更方式"), ("deliveryMode", "交付方式"), ("changeSummary", "本次修改"), ("purpose", "页面用途"), ("entry", "入口方式"), ("interaction", "关键交互"), ("designSource", "设计来源"), ("codingMode", "编码方式")]
    return f"""
    <section class="page" id="overview">
      <h1>{esc(data.get('title', '需求设计说明书'))}</h1>
      <div class="card"><h2>需求概括</h2><p>{esc(overview.get('summary', ''))}</p></div>
      <div class="card"><h2>导航结构</h2>{render_tree(data.get('navigation', []))}</div>
      {render_theme_resolution(data)}
      <div class="card"><h2>页面总览表</h2>{table_html(overview.get('pageOverview', []), page_cols)}</div>
      {render_requirement_coverage(data)}
      {render_entry_points(data)}
      <div class="card"><h2>总结性AI Coding指导</h2>{render_coding_summary(data.get('codingGuide', {}))}</div>
    </section>
    """


def optional_list_block(title, items):
    if not items:
        return ""
    return f"<div><strong>{esc(title)}</strong>{list_html(items)}</div>"


def optional_table_block(title, rows, columns):
    if not rows:
        return ""
    return f"<div><strong>{esc(title)}</strong>{table_html(rows, columns)}</div>"


def normalize_legacy_fields(items, mode):
    rows = []
    for item in items or []:
        if isinstance(item, dict):
            rows.append(item)
            continue
        text = str(item)
        name, sep, rest = text.partition("：")
        if not sep:
            name, sep, rest = text.partition(":")
        if mode == "form":
            rows.append({
                "name": name.strip() if sep else text,
                "component": "",
                "iduxComponent": "",
                "required": "",
                "default": "",
                "rules": rest.strip() if sep else "",
                "tips": "",
            })
        else:
            rows.append({
                "name": name.strip() if sep else text,
                "display": "",
                "iduxComponent": "",
                "description": rest.strip() if sep else "",
            })
    return rows


OVERVIEW_STYLE_LABELS = {
    "stat-number": "数字统计型",
    "pie-chart": "饼图",
    "line-chart": "折线图",
    "bar-chart": "条形图",
}


def render_overview_block_detail(block):
    """概览区块专用渲染（RULE-69）：形态说明行 + 指标表格（overviewMetrics）。"""
    details = []
    style = str(block.get("overviewStyle") or "").strip()
    if style:
        style_name = OVERVIEW_STYLE_LABELS.get(style, style)
        details.append(f'<p class="overview-style-line"><strong>概览形态：</strong>{esc(style_name)}（{esc(style)}）——形态枚举以已读取 Common Design 模板文档原文为准</p>')
    metrics = block.get("overviewMetrics") or []
    if isinstance(metrics, list) and metrics:
        metric_columns = [("name", "指标名称"), ("display", "展示形式"), ("iduxComponent", "组件名称"), ("iduxComponentVariantId", "组件编号"), ("description", "说明")]
        details.append(optional_table_block("概览指标", metrics, metric_columns))
    return "".join(details)


DETAIL_SUMMARY_CARD_COLUMNS = [
    ("component", "卡片组件"),
    ("icon", "左侧图标"),
    ("title", "对象名称标题"),
    ("tags", "标题属性标签"),
    ("supportingFields", "辅助信息"),
    ("actionPlacement", "操作位置"),
    ("sourceRef", "结构来源"),
]


def detail_summary_card_row(block):
    """把区块级 detailSummaryCard 归一为说明书中的单行结构契约。"""
    card = block.get("detailSummaryCard") if isinstance(block, dict) else None
    if not isinstance(card, dict):
        return None
    icon = card.get("icon")
    title = card.get("title")
    icon_field = icon.get("field") if isinstance(icon, dict) else card.get("iconField") or icon
    title_field = title.get("field") if isinstance(title, dict) else card.get("titleField") or title
    tags = title.get("tags") if isinstance(title, dict) else card.get("titleTags")
    supporting = card.get("supportingFields") or []
    if not isinstance(supporting, list):
        supporting = [supporting]
    return {
        "component": card.get("component") or "",
        "icon": icon_field or "",
        "title": title_field or "",
        "tags": "、".join(str(item) for item in (tags or [])) if isinstance(tags, list) else str(tags or ""),
        "supportingFields": "、".join(str(item.get("name") if isinstance(item, dict) else item) for item in supporting),
        "actionPlacement": card.get("actionPlacement") or "",
        "sourceRef": card.get("sourceRef") or "",
    }


def markdown_detail_summary_card(block):
    row = detail_summary_card_row(block)
    if not row:
        return ""
    return "**单对象详情概览卡片结构**\n\n" + markdown_table([row], DETAIL_SUMMARY_CARD_COLUMNS)


def render_detail_summary_card(block):
    row = detail_summary_card_row(block)
    if not row:
        return ""
    return optional_table_block("单对象详情概览卡片结构", [row], DETAIL_SUMMARY_CARD_COLUMNS)


def _visual_design_targets(page):
    """归一化页面级/区块级视觉增强声明，供 Markdown 与预览共用。"""
    targets = []
    visual = page.get("visualDesign")
    if isinstance(visual, dict):
        declared = visual.get("targets")
        if isinstance(declared, list):
            inherited_mode = visual.get("mode") or visual.get("defaultMode") or "standard"
            for item in declared:
                if not isinstance(item, dict):
                    continue
                normalized = dict(item)
                normalized.setdefault("mode", inherited_mode)
                targets.append(normalized)
        elif visual.get("mode"):
            item = dict(visual)
            item.setdefault("sectionId", "page")
            targets.append(item)
    for index, block in enumerate(page.get("sections") or []):
        if not isinstance(block, dict) or not isinstance(block.get("visualDesign"), dict):
            continue
        item = dict(block.get("visualDesign") or {})
        item.setdefault("sectionId", block.get("id") or block.get("title") or block.get("type") or f"section-{index}")
        targets.append(item)
    return targets


def _visual_target_for_block(page, block, index):
    keys = {str(block.get("id") or "").strip(), str(block.get("title") or "").strip(),
            str(block.get("type") or "").strip(), f"section-{index}"} - {""}
    for target in _visual_design_targets(page):
        sid = str(target.get("sectionId") or "").strip()
        if sid in keys:
            return target
    return None


def _page_visual_mode_label(page):
    targets = [item for item in _visual_design_targets(page)
               if str(item.get("mode") or "").strip().lower() == "enhanced"]
    if not targets:
        return "标准模式（standard）"
    if any(str(item.get("sectionId") or "").strip().lower() == "page" for item in targets):
        return "整页视觉增强（enhanced）"
    return "局部视觉增强（enhanced）"


def render_visual_design(target, heading="视觉呈现"):
    """渲染 AI 基于信息设计推导出的视觉方案；不把视觉方案强制为固定模板。"""
    if not isinstance(target, dict) or str(target.get("mode") or "").strip().lower() != "enhanced":
        return ""
    parts = [f'<div class="visual-design"><strong>{esc(heading)}</strong>']
    meta = []
    for key, label in (("reason", "设计理由"), ("visualIntent", "视觉目标"), ("visualTone", "视觉基调")):
        if target.get(key):
            meta.append({"key": label, "value": target.get(key)})
    if meta:
        parts.append(table_html(meta, [("key", "项目"), ("value", "说明")]))
    traits = target.get("informationTraits") or []
    expressions = target.get("selectedExpression") or []
    if traits:
        parts.append(f"<p><strong>信息特征：</strong>{esc('、'.join(str(x) for x in traits))}</p>")
    if expressions:
        parts.append(f"<p><strong>推荐表达方式：</strong>{esc('、'.join(str(x) for x in expressions))}</p>")
    mappings = []
    for item in target.get("dataMapping") or []:
        if isinstance(item, dict):
            mappings.append({"data": item.get("data", ""), "expression": item.get("expression", ""), "purpose": item.get("purpose", "")})
    if mappings:
        parts.append(table_html(mappings, [("data", "业务数据"), ("expression", "视觉表达"), ("purpose", "业务目的")]))
    constraints = target.get("implementationConstraints") or []
    if constraints:
        parts.append(optional_list_block("视觉实现边界", constraints))
    parts.append("</div>")
    return "".join(parts)


def render_block_detail(block):
    details = []
    block_type = str(block.get("type") or block.get("title") or "")
    table_columns = [("name", "字段名称"), ("display", "展示形式"), ("iduxComponent", "组件名称"), ("iduxComponentVariantId", "组件编号"), ("columnAttrs", "列属性"), ("description", "说明")]
    form_columns = [("name", "字段名称"), ("component", "组件类型"), ("iduxComponent", "iDux组件名称"), ("iduxComponentVariantId", "组件编号"), ("required", "必填"), ("default", "默认值"), ("rules", "选项/规则"), ("tips", "提示信息或联动关系")]

    html_text = optional_list_block("工具栏/筛选搜索", block.get("toolbar", []))
    if html_text:
        details.append(html_text)

    overview_html = render_overview_block_detail(block)
    if overview_html:
        details.append(overview_html)

    summary_card_html = render_detail_summary_card(block)
    if summary_card_html:
        details.append(summary_card_html)

    filter_mode = block.get("filterMode") or block.get("filterType")
    filter_source = block.get("filterSource")
    filter_component = block.get("filterComponent") or block.get("filterContainerComponent")
    filter_component_description = block.get("filterComponentDescription")
    filter_fields = normalize_component_rows(block.get("filterFields") or [])
    if filter_mode or filter_source or filter_component or filter_component_description or filter_fields:
        filter_intro = []
        if filter_source:
            filter_intro.append(f"筛选方式来源：{esc(filter_source)}")
        if filter_mode:
            filter_intro.append(f"筛选组件类型：{esc(filter_mode)}")
        if filter_component:
            filter_intro.append(f"筛选容器/组合组件：{esc(filter_component)}")
        if filter_component_description:
            filter_intro.append(f"组件使用说明：{esc(filter_component_description)}")
        filter_html = optional_list_block("筛选区组件说明", filter_intro)
        filter_table = optional_table_block("筛选字段", filter_fields, [("name", "字段名称"), ("component", "组件/筛选方式"), ("mode", "匹配方式"), ("options", "选项范围"), ("default", "默认值"), ("description", "说明")])
        details.append(filter_html + filter_table)

    table_fields = block.get("tableFields") or block.get("columns") or []
    form_fields = block.get("formFields") or []
    legacy_fields = block.get("fields", [])
    if not table_fields and not form_fields and legacy_fields:
        if "表单" in block_type:
            form_fields = normalize_legacy_fields(legacy_fields, "form")
        elif "表格" in block_type or "列表" in block_type:
            table_fields = normalize_legacy_fields(legacy_fields, "table")

    html_text = optional_table_block("表格字段", normalize_component_rows(table_fields), table_columns)
    if html_text:
        details.append(html_text)
    html_text = optional_table_block("表单字段", normalize_component_rows(form_fields), form_columns)
    if html_text:
        details.append(html_text)

    if legacy_fields and not table_fields and not form_fields:
        html_text = optional_list_block("字段/指标", legacy_fields)
        if html_text:
            details.append(html_text)

    if block.get("actions"):
        html_text = optional_table_block("按钮/可点击操作", normalize_action_rows(block.get("actions")), ACTION_COLUMNS)
        if html_text:
            details.append(html_text)
    if block.get("rowActions"):
        html_text = optional_table_block("行内操作（操作列）", normalize_action_rows(block.get("rowActions")), ACTION_COLUMNS)
        if html_text:
            details.append(html_text)
    detail_map = [
        ("displayRules", "展示形式与取值范围"),
        ("interactionNotes", "交互、反馈与状态说明"),
        ("validationRules", "校验、联动与边界状态"),
    ]
    for key, label in detail_map:
        html_text = optional_list_block(label, block.get(key, []))
        if html_text:
            details.append(html_text)
    if not details:
        return ""
    return '<div class="stack">' + "".join(details) + "</div>"


def render_template_contract(page):
    template_contract = page.get("templateContract") or {}
    wireframe_data = page.get("wireframe") or page.get("asciiWireframe") or {}
    if not isinstance(wireframe_data, dict):
        wireframe_data = {}
    template_id = str(template_contract.get("templateId") or wireframe_data.get("templateId") or "").strip()
    if not template_id:
        return ""
    navigation_type = str(template_contract.get("navigationType") or wireframe_data.get("navigationType") or "").strip()
    template_source = str(template_contract.get("templateSource") or wireframe_data.get("layoutSource") or "").strip()
    template = _TEMPLATE_REGISTRY.get(template_id, {})
    lines = []
    base = f"（custom，base：{esc(template_contract.get('baseTemplateId', ''))}）" if template_id == "custom" else ""
    lines.append(f"templateId：{esc(template_id)}{base}；navigationType：{esc(navigation_type or '-')}")
    if template_source:
        lines.append(f"templateSource：{esc(template_source)}")
    required = template_contract.get("requiredRegions") or template.get("requiredRegions") or []
    if required:
        lines.append(f"模板必需区域：{esc('、'.join(required))}")
    region_order = template_contract.get("regionOrder") or []
    if region_order:
        lines.append(f"区域顺序：{esc('、'.join(region_order))}")
    footer_contract = template.get("footer") or {}
    if footer_contract:
        align = footer_contract.get("alignment") or "-"
        footer_note = f"底部操作契约：对齐方式：{align}（{'必填' if footer_contract.get('required') else '可选'}）"
        button_order = footer_contract.get("buttonOrder") or []
        if button_order:
            footer_note += f"；按钮顺序：{esc('、'.join(footer_button_label(b) for b in button_order))}"
        lines.append(footer_note)
    return f"<div><strong>模板契约</strong>{list_html(lines)}</div>"


def render_page_coding(page):
    guide = page.get("codingGuide", {})
    contract_html = render_template_contract(page)
    identity_html = render_existing_page_identity(page)
    boundary_html = render_existing_change_boundary(page, coding=True)
    if not guide:
        return contract_html + identity_html + boundary_html + "<p class=\"muted\">暂无页面级Coding指导</p>"
    guide_with_page = dict(guide)
    guide_with_page["_page"] = page
    return contract_html + identity_html + boundary_html + render_coding_summary(guide_with_page, mode="page")


def page_navigation(page, inherited_nav=None):
    nav = page.get("navigation") or {}
    if not nav:
        nav_path = str(page.get("navPath") or "").strip()
        if nav_path:
            parts = [item.strip() for item in nav_path.split("/")]
            nav = {
                "primary": parts[0] if len(parts) > 0 else "",
                "secondary": parts[1] if len(parts) > 1 else "",
                "tertiary": parts[2] if len(parts) > 2 else "",
                "tab": parts[3] if len(parts) > 3 else "",
            }
    if not nav and inherited_nav:
        nav = inherited_nav
    return nav


def normalize_footer_actions(value):
    if isinstance(value, dict):
        actions = value.get("actions") or []
        normalized = []
        for action in actions:
            if isinstance(action, dict):
                label = action.get("label") or action.get("name") or action.get("text") or ""
                kind = action.get("type") or action.get("kind") or ""
                normalized.append(f"{label}{f'（{kind}）' if kind else ''}".strip())
            else:
                normalized.append(str(action))
        return {
            "visible": bool(value.get("visible", bool(actions))),
            "container_type": str(value.get("containerType") or value.get("container") or ""),
            "alignment": str(value.get("alignment") or ""),
            "source": str(value.get("source") or value.get("ruleSource") or ""),
            "actions": normalized,
        }
    if isinstance(value, list):
        return {"visible": bool(value and value != ["无"]), "container_type": "", "alignment": "", "source": "", "actions": [str(item) for item in value]}
    if value:
        return {"visible": True, "container_type": "", "alignment": "", "source": "", "actions": [str(value)]}
    return {"visible": False, "container_type": "", "alignment": "", "source": "", "actions": []}


def render_footer_actions(page):
    footer = normalize_footer_actions(page.get("footerActions", []))
    if not footer["visible"]:
        return "<p class=\"muted\">无</p>"
    meta = []
    if footer["container_type"]:
        meta.append(f"容器：{footer['container_type']}")
    if footer["alignment"]:
        meta.append(f"对齐：{footer['alignment']}")
    if footer["source"]:
        meta.append(f"规则来源：{footer['source']}")
    meta_html = f"<p><strong>布局约束：</strong>{esc('；'.join(meta))}</p>" if meta else ""
    return meta_html + list_html(footer["actions"])


def render_navigation_table(page, inherited_nav=None):
    nav = page_navigation(page, inherited_nav)
    rows = [{
        "primary": nav.get("primary", ""),
        "secondary": nav.get("secondary", ""),
        "tertiary": nav.get("tertiary", ""),
        "tab": nav.get("tab", ""),
    }]
    columns = [("primary", "一级导航"), ("secondary", "二级导航"), ("tertiary", "三级导航"), ("tab", "Tab页面")]
    return table_html(rows, columns)


def render_existing_change_boundary(page, coding=False):
    scope = _existing_change_scope(page)
    if scope is None:
        return ""
    title = "增量修改编码边界" if coding else "已有页面增量修改边界"
    rows = []
    for key, label in (("preserve", "保留不改"), ("add", "本次新增"), ("modify", "本次修改"),
                       ("remove", "本次删除"), ("placementNotes", "位置关系")):
        values = _scope_values(scope, key)
        if values:
            rows.append({"kind": label, "content": "；".join(values)})
    table = table_html(rows, [("kind", "范围类型"), ("content", "内容")]) if rows else ""
    statement = "" if coding else f'<p>{esc(EXISTING_CHANGE_STATEMENT)}</p>'
    return f'<div class="change-boundary"><h3>{esc(title)}</h3>{statement}{table}</div>'


def render_restore_requirement(page):
    requirement = page.get("restoreRequirement") or page.get("pageTypeRestoreRequirement")
    if not requirement:
        return ""
    if isinstance(requirement, dict):
        parts = ["<h3>页面类型还原要求</h3>"]
        description = requirement.get("description") or requirement.get("requirement") or ""
        if description:
            parts.append(f"<p>{esc(description)}</p>")
        components = normalize_component_rows(requirement.get("components") or requirement.get("componentMapping") or [])
        if components:
            parts.append(table_html(components, [("area", "页面骨架区域"), ("iduxComponent", "组件名称"), ("iduxComponentVariantId", "组件编号"), ("source", "组件来源"), ("usage", "还原要求")]))
        return "".join(parts)
    if isinstance(requirement, list):
        return f"<h3>页面类型还原要求</h3>{list_html(requirement)}"
    return f"<h3>页面类型还原要求</h3><p>{esc(requirement)}</p>"


def render_wireframe(page):
    shared_with = str(page.get("wireframeSharedWith") or "").strip()
    shared_diff = str(page.get("wireframeDiff") or "").strip()
    if shared_with:
        """RULE-62 共用线框页面：不重复绘制，渲染与主页面的共用关系与差异说明。"""
        parts = ["<div class=\"wireframe-block\"><h3>Wireframe / ASCII 线框图（共用）</h3>"]
        parts.append(f"<p>本页面与 <strong>{esc(shared_with)}</strong> 共用同一线框图（UI 完全一致），不重复绘制。"
                     "布局、区域结构与底部操作以主页面线框图为准。</p>")
        if shared_diff:
            parts.append(f"<p><strong>与本页差异：</strong>{esc(shared_diff)}</p>")
        else:
            parts.append("<p class=\"wireframe-warning\">未描述与主页面的差异（wireframeDiff 为空），请补充差异说明。</p>")
        parts.append("</div>")
        return "".join(parts)
    wireframe_data = page.get("wireframe") or page.get("asciiWireframe") or ""
    if isinstance(wireframe_data, dict):
        wireframe_text = str(wireframe_data.get("ascii") or wireframe_data.get("text") or "").strip()
        note = str(wireframe_data.get("note") or wireframe_data.get("description") or page.get("wireframeNote") or page.get("wireframeDescription") or "").strip()
        layout_source = str(wireframe_data.get("layoutSource") or "").strip()
        variants = wireframe_data.get("variants") or []
        if not wireframe_text and not note and not layout_source and not variants:
            return ""
        parts = ["<div class=\"wireframe-block\"><h3>Wireframe / ASCII 线框图</h3>"]
        if wireframe_text:
            if len(wireframe_text) < 8:
                parts.append("<p class=\"wireframe-warning\">线框图内容过短，未按页面模板完整绘制，请检查设计说明。</p>")
            parts.append(f"<pre>{esc(wireframe_text)}</pre>")
        if note:
            parts.append(f"<p>{esc(note)}</p>")
        if layout_source:
            parts.append(f"<p><strong>线框图结构依据：</strong>{esc(layout_source)}</p>")
        if variants:
            rendered_variants = [v for v in variants if str((v or {}).get("ascii") or "").strip()]
            if rendered_variants:
                parts.append("<h4>线框变体（Wireframe Variants）</h4>")
                for variant in rendered_variants:
                    vid = esc(str(variant.get("id") or ""))
                    preserve = esc("、".join(variant.get("preserveRegions") or []))
                    changed = esc("、".join(variant.get("changedRegions") or []))
                    var_ascii = esc(str(variant.get("ascii") or "").strip())
                    parts.append(f"<div class=\"variant-block\"><p><strong>变体 {vid}</strong>"
                                 + (f"　保留区域：{preserve}" if preserve else "")
                                 + (f"　变化区域：{changed}" if changed else "") + "</p>")
                    if var_ascii:
                        parts.append(f"<pre>{var_ascii}</pre>")
                    parts.append("</div>")
        parts.append("</div>")
        return "".join(parts)

    wireframe = str(wireframe_data).strip()
    if not wireframe:
        return ""
    note = str(page.get("wireframeNote") or page.get("wireframeDescription") or "").strip()
    note_html = f"<p>{esc(note)}</p>" if note else ""
    return f"<div class=\"wireframe-block\"><h3>Wireframe / ASCII 线框图</h3>{note_html}<pre>{esc(wireframe)}</pre></div>"


def render_page(page, inherited_nav=None):
    sections = []
    for index, block in enumerate(page.get("sections", [])):
        block_visual = render_visual_design(_visual_target_for_block(page, block, index))
        sections.append(f"""
        <div class="section-block">
          <h3>{esc(block.get('title', '未命名区块'))}</h3>
          <p>{esc(block.get('description', ''))}</p>
          {render_block_detail(block)}
          {block_visual}
        </div>
        """)
    page_visual = next((item for item in _visual_design_targets(page)
                        if str(item.get("sectionId") or "").strip().lower() == "page"
                        and str(item.get("mode") or "").strip().lower() == "enhanced"), None)
    page_visual_html = render_visual_design(page_visual, "整页视觉呈现")
    return f"""
    <section class="page" id="page-{esc(slug(page.get('id', 'page')))}">
      <h1>{esc(page_label(page))}</h1>
      <div class="card"><h2>页面基础信息</h2><dl class="meta-list"><dt>页面目标</dt><dd>{esc(page.get('purpose', ''))}</dd><dt>页面类型</dt><dd>{esc(page.get('type', ''))}</dd><dt>页面布局</dt><dd>{esc(page.get('layout', ''))}</dd><dt>视觉模式</dt><dd>{esc(_page_visual_mode_label(page))}</dd></dl>{render_navigation_table(page, inherited_nav)}{render_existing_page_identity(page)}{render_restore_requirement(page)}</div>
      {render_wireframe(page)}
      <div class="card"><h2>页面内容区块</h2>{render_existing_change_boundary(page)}{page_visual_html}{''.join(sections)}</div>
      <div class="card"><h2>底部操作</h2>{render_footer_actions(page)}</div>
      <div class="card"><h2>页面级AI Coding指导</h2>{render_page_coding(page)}</div>
    </section>
    """


def page_label(page):
    page_id = page.get("id") or ""
    name = page.get("name") or "未命名页面"
    return f"{page_id}-{name}" if page_id else name


def build_navigation(data, pages):
    entries = ["<div class='nav-section'>总览</div>", "<button class='nav-item active' data-target='overview'>总览</button>"]
    for page, _ in pages:
        entries.append(f"<button class='nav-item nav-indent-1' data-target='page-{esc(slug(page.get('id', 'page')))}'>{esc(page_label(page))}</button>")
    return "\n".join(entries)


def _flatten_pages(pages, inherited_nav=None):
    """递归展开 pages 及其 children 中的页面对象，产出 (page, navigation) 序列。

    规范要求每个页面/弹窗/抽屉都是 pages 数组的独立元素，children 只允许子容器 ID 引用（字符串）；
    本函数作为兜底：若 children 中仍出现页面对象（dict 且含 id），也展开渲染，保证 HTML 不丢页。
    """
    result = []
    for page in pages or []:
        nav = page.get("navigation") or inherited_nav or {}
        result.append((page, nav))
        for child in page.get("children") or []:
            if isinstance(child, dict) and child.get("id"):
                result.extend(_flatten_pages([child], nav))
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--template-registry", default=str(_TEMPLATE_REGISTRY_PATH))
    parser.add_argument("--allow-legacy-wireframe", action="store_true")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    output_path = Path(args.output).resolve()
    data = json.loads(input_path.read_text(encoding="utf-8"))
    pages = _flatten_pages(data.get("pages", []))

    strict = not args.allow_legacy_wireframe

    validator = Path(__file__).resolve().parent / "validate_demo_spec.py"
    cmd = [sys.executable, str(validator), "--input", str(input_path), "--template-registry", str(args.template_registry)]
    if strict:
        cmd.append("--strict")
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    report = {}
    if proc.stdout.strip():
        try:
            report = json.loads(proc.stdout)
        except json.JSONDecodeError:
            report = {}
    validation_ok = bool(report.get("valid", False))
    validation_errors = report.get("errors") or []

    if strict and not validation_ok:
        sys.stderr.write(proc.stdout or "")
        print(json.dumps({"status": "validation_failed", "errorCount": len(validation_errors), "errors": validation_errors}, ensure_ascii=False))
        sys.exit(1)

    legacy = any(isinstance(p.get("wireframe"), str) or isinstance(p.get("asciiWireframe"), str) for p in data.get("pages", []))
    validation_info = {"status": "passed" if validation_ok and not legacy else ("warning" if not strict else "failed"), "legacy": legacy}

    template = Path(__file__).resolve().parents[1] / "assets" / "demo-spec-template.html"
    html_text = template.read_text(encoding="utf-8")
    html_text = html_text.replace("{{TITLE}}", esc(data.get("title", "需求设计说明书")))
    html_text = html_text.replace("{{NAV}}", build_navigation(data, pages))
    html_text = html_text.replace("{{SOURCE_CONTENT}}", render_markdown_source(data, pages))
    html_text = html_text.replace("{{PREVIEW_CONTENT}}", render_preview_content(data, pages, validation_info))
    output_path.write_text(html_text, encoding="utf-8")
    print(json.dumps({"status": "success", "validationStatus": validation_info["status"], "warningCount": report.get("warningCount", 0), "infoCount": report.get("infoCount", 0), "variantCoverage": _variant_coverage(data), "output": str(output_path)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
