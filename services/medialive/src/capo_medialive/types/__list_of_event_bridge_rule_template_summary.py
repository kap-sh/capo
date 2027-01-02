"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfEventBridgeRuleTemplateSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.event_bridge_rule_template_summary

__listOfEventBridgeRuleTemplateSummary: TypeAlias = list[
    "capo_medialive.types.event_bridge_rule_template_summary.EventBridgeRuleTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEventBridgeRuleTemplateSummary:
    import capo_medialive.types.event_bridge_rule_template_summary

    out: __listOfEventBridgeRuleTemplateSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.event_bridge_rule_template_summary._deserialize_json(
                item
            )
        )
    return out
