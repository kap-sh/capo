"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAssociationAnalysisRuleTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association_analysis_rule_type

ConfiguredTableAssociationAnalysisRuleTypeList: TypeAlias = list[
    "capo_cleanrooms.types.configured_table_association_analysis_rule_type.ConfiguredTableAssociationAnalysisRuleType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConfiguredTableAssociationAnalysisRuleTypeList:
    import capo_cleanrooms.types.configured_table_association_analysis_rule_type

    out: ConfiguredTableAssociationAnalysisRuleTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.configured_table_association_analysis_rule_type._deserialize_json(
                item
            )
        )
    return out
