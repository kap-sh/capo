"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesMetadataListV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_metadata_v2

AutomationRulesMetadataListV2: TypeAlias = list[
    "capo_securityhub.types.automation_rules_metadata_v2.AutomationRulesMetadataV2"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomationRulesMetadataListV2:
    import capo_securityhub.types.automation_rules_metadata_v2

    out: AutomationRulesMetadataListV2 = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.automation_rules_metadata_v2._deserialize_json(item)
        )
    return out
