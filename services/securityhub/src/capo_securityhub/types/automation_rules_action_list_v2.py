"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesActionListV2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_action_v2

AutomationRulesActionListV2: TypeAlias = list[
    "capo_securityhub.types.automation_rules_action_v2.AutomationRulesActionV2"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutomationRulesActionListV2) -> list:
    import capo_securityhub.types.automation_rules_action_v2

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.automation_rules_action_v2._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AutomationRulesActionListV2:
    import capo_securityhub.types.automation_rules_action_v2

    out: AutomationRulesActionListV2 = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.automation_rules_action_v2._deserialize_json(item)
        )
    return out
