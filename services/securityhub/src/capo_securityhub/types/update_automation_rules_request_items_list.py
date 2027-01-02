"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateAutomationRulesRequestItemsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.update_automation_rules_request_item

UpdateAutomationRulesRequestItemsList: TypeAlias = list[
    "capo_securityhub.types.update_automation_rules_request_item.UpdateAutomationRulesRequestItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAutomationRulesRequestItemsList) -> list:
    import capo_securityhub.types.update_automation_rules_request_item

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.update_automation_rules_request_item._serialize_json(
                item
            )
        )
    return out
