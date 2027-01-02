"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAnalysisRuleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_analysis_rule_type

ConfiguredTableAnalysisRuleTypeList: TypeAlias = list[
    "capo_cleanrooms.types.configured_table_analysis_rule_type.ConfiguredTableAnalysisRuleType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredTableAnalysisRuleTypeList:
    import capo_cleanrooms.types.configured_table_analysis_rule_type

    out: ConfiguredTableAnalysisRuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.configured_table_analysis_rule_type._deserialize_json(
                item
            )
        )
    return out
