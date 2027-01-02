"""Generated from Smithy shape ``com.amazonaws.securityhub#UnprocessedAutomationRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.unprocessed_automation_rule

UnprocessedAutomationRulesList: TypeAlias = list[
    "capo_securityhub.types.unprocessed_automation_rule.UnprocessedAutomationRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedAutomationRulesList:
    import capo_securityhub.types.unprocessed_automation_rule

    out: UnprocessedAutomationRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.unprocessed_automation_rule._deserialize_json(item)
        )
    return out
