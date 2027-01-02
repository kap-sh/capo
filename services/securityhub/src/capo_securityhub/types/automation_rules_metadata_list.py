"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_metadata

AutomationRulesMetadataList: TypeAlias = list[
    "capo_securityhub.types.automation_rules_metadata.AutomationRulesMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomationRulesMetadataList:
    import capo_securityhub.types.automation_rules_metadata

    out: AutomationRulesMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.automation_rules_metadata._deserialize_json(item)
        )
    return out
