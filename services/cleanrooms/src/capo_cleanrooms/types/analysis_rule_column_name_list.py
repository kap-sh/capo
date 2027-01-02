"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisRuleColumnNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_rule_column_name

AnalysisRuleColumnNameList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_rule_column_name.AnalysisRuleColumnName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisRuleColumnNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AnalysisRuleColumnNameList:
    return [item for item in data if item is not None]
