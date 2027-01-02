"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_config

AutomationRulesConfigList: TypeAlias = list[
    "capo_securityhub.types.automation_rules_config.AutomationRulesConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomationRulesConfigList:
    import capo_securityhub.types.automation_rules_config

    out: AutomationRulesConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.automation_rules_config._deserialize_json(item)
        )
    return out
