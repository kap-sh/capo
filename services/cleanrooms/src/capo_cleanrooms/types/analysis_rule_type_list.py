"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisRuleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_rule_type

AnalysisRuleTypeList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_rule_type.AnalysisRuleType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisRuleTypeList:
    import capo_cleanrooms.types.analysis_rule_type

    out: AnalysisRuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.analysis_rule_type._deserialize_json(item))
    return out
