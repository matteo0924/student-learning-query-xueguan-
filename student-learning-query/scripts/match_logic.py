"""
学情数据跨表匹配逻辑参考脚本
用途：演示学员数据跨表查询、合并、冲突检测的核心逻辑
实际使用时，需根据钉钉文档 API 或具体数据源进行适配
"""

from dataclasses import dataclass, field
from typing import Optional
from enum import Enum


# ========== 数据结构定义 ==========

class MatchStatus(Enum):
    SUCCESS = "success"          # 全部表格匹配成功
    PARTIAL = "partial"          # 部分附表数据缺失
    CONFLICT = "conflict"        # 字段数据存在冲突
    FAILED = "failed"            # 核心表匹配失败


@dataclass
class TableMatchResult:
    table_name: str
    status: str          # "matched" | "empty" | "missing"
    data: dict = field(default_factory=dict)
    conflicts: list = field(default_factory=list)


@dataclass
class StudentMatchResult:
    student_id: str
    student_name: str
    overall_status: MatchStatus
    table_results: list[TableMatchResult] = field(default_factory=list)
    merged_data: dict = field(default_factory=dict)
    conflict_fields: list = field(default_factory=list)
    status_message: str = ""


# ========== 字段映射规则 ==========

FIELD_ALIASES = {
    "总分": ["总分", "考试总分", "综合得分", "总成绩"],
    "班级排名": ["班级排名", "班排", "班级名次"],
    "年级排名": ["年级排名", "校排", "年级名次"],
    "出勤率": ["出勤率", "出勤情况", "到课率"],
    "作业完成率": ["作业完成率", "作业情况", "提交率"],
    "学员姓名": ["学员姓名", "姓名", "学生姓名"],
    "学员编号": ["学员编号", "编号", "学号", "学生编号"],
}

# 核心表（缺失时阻断生成报告）
CORE_TABLES = ["基础学情表", "历次考试成绩表"]

# 附表（缺失时不阻断，标注"暂无数据"）
AUXILIARY_TABLES = ["知识点薄弱清单表", "学员画像表", "面谈记录表"]


def normalize_field_name(field_name: str) -> str:
    """将原始字段名标准化为统一字段名"""
    for standard_name, aliases in FIELD_ALIASES.items():
        if field_name in aliases:
            return standard_name
    return field_name


def normalize_row(row: dict) -> dict:
    """将一行数据的所有字段名标准化"""
    return {normalize_field_name(k): v for k, v in row.items()}


# ========== 核心匹配逻辑 ==========

def find_student_by_id(table_data: list[dict], student_id: str) -> Optional[dict]:
    """按学员编号精确查找（优先级最高）"""
    for row in table_data:
        normalized = normalize_row(row)
        if str(normalized.get("学员编号", "")).strip() == str(student_id).strip():
            return normalized
    return None


def find_students_by_name(table_data: list[dict], name: str) -> list[dict]:
    """按姓名查找（可能返回多个重名学员）"""
    results = []
    for row in table_data:
        normalized = normalize_row(row)
        if normalized.get("学员姓名", "").strip() == name.strip():
            results.append(normalized)
    return results


def validate_name_id_match(student_id: str, student_name: str, row: dict) -> bool:
    """校验编号和姓名是否匹配"""
    row_id = str(row.get("学员编号", "")).strip()
    row_name = row.get("学员姓名", "").strip()
    return row_id == str(student_id).strip() and row_name == student_name.strip()


def detect_conflicts(field_name: str, value1, value2, source1: str, source2: str) -> dict:
    """检测两表之间同一字段的冲突"""
    if str(value1).strip() != str(value2).strip():
        return {
            "field": field_name,
            "values": [
                {"source": source1, "value": value1},
                {"source": source2, "value": value2},
            ],
            "message": f"字段「{field_name}」在「{source1}」和「{source2}」中的值不一致，请人工核实"
        }
    return {}


def merge_student_data(table_results: list[TableMatchResult]) -> tuple[dict, list]:
    """
    合并多表数据，返回 (merged_data, conflicts)
    - 相同字段出现冲突时，保留所有版本并标注
    - 相同字段值一致时，直接合并
    """
    merged = {}
    conflicts = []
    field_sources = {}   # 记录每个字段来自哪个表

    for result in table_results:
        if result.status != "matched":
            continue
        for key, value in result.data.items():
            if key in ["学员编号", "学员姓名"]:
                merged[key] = value
                continue
            if key not in merged:
                merged[key] = value
                field_sources[key] = result.table_name
            else:
                conflict = detect_conflicts(
                    key, merged[key], value,
                    field_sources[key], result.table_name
                )
                if conflict:
                    conflicts.append(conflict)
                    # 保留所有版本
                    if key + "_冲突" not in merged:
                        merged[key + "_冲突"] = [
                            {"source": field_sources[key], "value": merged[key]},
                            {"source": result.table_name, "value": value},
                        ]
                    else:
                        merged[key + "_冲突"].append(
                            {"source": result.table_name, "value": value}
                        )

    return merged, conflicts


def match_student_across_tables(
    student_id: str,
    student_name: str,
    all_tables: dict[str, list[dict]]  # {表名: 表数据}
) -> StudentMatchResult:
    """
    主入口：跨表匹配单个学员
    - student_id: 学员编号（优先）
    - student_name: 学员姓名（二次校验）
    - all_tables: 所有表数据字典
    """
    table_results = []
    core_failed = []

    for table_name, table_data in all_tables.items():
        if student_id:
            row = find_student_by_id(table_data, student_id)
            if row:
                # 校验姓名
                if student_name and row.get("学员姓名", "").strip() != student_name.strip():
                    status = "conflict"
                    result = TableMatchResult(
                        table_name=table_name,
                        status="conflict",
                        data=row,
                        conflicts=[{
                            "field": "学员姓名",
                            "expected": student_name,
                            "found": row.get("学员姓名"),
                            "message": f"编号「{student_id}」在「{table_name}」中对应的姓名为「{row.get('学员姓名')}」，与输入姓名「{student_name}」不匹配"
                        }]
                    )
                else:
                    result = TableMatchResult(table_name=table_name, status="matched", data=row)
            else:
                result = TableMatchResult(table_name=table_name, status="missing", data={})
                if table_name in CORE_TABLES:
                    core_failed.append(table_name)
        else:
            result = TableMatchResult(table_name=table_name, status="missing", data={})

        table_results.append(result)

    # 若核心表缺失，阻断生成
    if core_failed:
        return StudentMatchResult(
            student_id=student_id,
            student_name=student_name,
            overall_status=MatchStatus.FAILED,
            table_results=table_results,
            status_message=f"数据匹配失败：核心表【{'、'.join(core_failed)}】中未找到该学员数据，请核对学员编号/姓名，或补充对应表格数据"
        )

    merged_data, conflicts = merge_student_data(table_results)
    missing_aux = [r.table_name for r in table_results if r.status == "missing" and r.table_name in AUXILIARY_TABLES]

    if conflicts:
        overall_status = MatchStatus.CONFLICT
        msg = f"数据存在冲突，请人工核实：{[c['field'] for c in conflicts]}"
    elif missing_aux:
        overall_status = MatchStatus.PARTIAL
        msg = f"部分附表数据缺失：{'、'.join(missing_aux)}，对应模块已标注「暂无数据」"
    else:
        overall_status = MatchStatus.SUCCESS
        msg = "全部表格匹配成功 ✅"

    return StudentMatchResult(
        student_id=student_id,
        student_name=student_name,
        overall_status=overall_status,
        table_results=table_results,
        merged_data=merged_data,
        conflict_fields=conflicts,
        status_message=msg
    )


def format_match_status_panel(result: StudentMatchResult) -> str:
    """格式化数据匹配状态面板（报告前展示）"""
    lines = ["### 【数据匹配状态】"]
    for tr in result.table_results:
        if tr.status == "matched":
            lines.append(f"✅ {tr.table_name}：匹配成功")
        elif tr.status == "missing":
            icon = "❗" if tr.table_name in CORE_TABLES else "⚠️"
            lines.append(f"{icon} {tr.table_name}：数据为空，请补充录入")
        elif tr.status == "conflict":
            lines.append(f"❗ {tr.table_name}：字段数据存在冲突，请人工核对")
    if result.conflict_fields:
        lines.append("\n**冲突详情：**")
        for c in result.conflict_fields:
            lines.append(f"- {c.get('message', '')}")
    lines.append(f"\n**整体状态**：{result.status_message}")
    return "\n".join(lines)


# ========== 批量匹配（群体分析） ==========

def batch_match_students(
    student_list: list[tuple[str, str]],  # [(编号, 姓名), ...]
    all_tables: dict[str, list[dict]]
) -> list[StudentMatchResult]:
    """批量跨表匹配，用于群体学情复盘"""
    return [
        match_student_across_tables(sid, sname, all_tables)
        for sid, sname in student_list
    ]


def generate_batch_exception_report(results: list[StudentMatchResult]) -> str:
    """生成批量匹配异常清单"""
    failed = [r for r in results if r.overall_status == MatchStatus.FAILED]
    partial = [r for r in results if r.overall_status == MatchStatus.PARTIAL]
    conflict = [r for r in results if r.overall_status == MatchStatus.CONFLICT]

    lines = ["## 数据匹配说明"]
    if not (failed or partial or conflict):
        lines.append("✅ 所有学员数据匹配正常")
        return "\n".join(lines)
    if failed:
        lines.append(f"\n❗ 匹配失败（共 {len(failed)} 人，需优先处理）：")
        for r in failed:
            lines.append(f"  - {r.student_name}（{r.student_id}）：{r.status_message}")
    if conflict:
        lines.append(f"\n⚠️ 数据冲突（共 {len(conflict)} 人，需人工核实）：")
        for r in conflict:
            lines.append(f"  - {r.student_name}（{r.student_id}）：{r.status_message}")
    if partial:
        lines.append(f"\n📋 附表数据缺失（共 {len(partial)} 人，可后续补录）：")
        for r in partial:
            lines.append(f"  - {r.student_name}（{r.student_id}）：{r.status_message}")
    return "\n".join(lines)


if __name__ == "__main__":
    # 使用示例
    print("学情跨表匹配逻辑加载完成。")
    print("实际使用时，请将 all_tables 替换为从钉钉文档/其他数据源读取的真实数据。")
