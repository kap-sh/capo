"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IntermediateTableAnalysisRuleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.intermediate_table_analysis_rule_type

IntermediateTableAnalysisRuleTypeList: TypeAlias = list[
    "capo_cleanrooms.types.intermediate_table_analysis_rule_type.IntermediateTableAnalysisRuleType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IntermediateTableAnalysisRuleTypeList:
    import capo_cleanrooms.types.intermediate_table_analysis_rule_type

    out: IntermediateTableAnalysisRuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.intermediate_table_analysis_rule_type._deserialize_json(
                item
            )
        )
    return out
