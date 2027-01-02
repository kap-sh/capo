"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfEventBridgeRuleTemplateGroupSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.event_bridge_rule_template_group_summary

__listOfEventBridgeRuleTemplateGroupSummary: TypeAlias = list[
    "capo_medialive.types.event_bridge_rule_template_group_summary.EventBridgeRuleTemplateGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEventBridgeRuleTemplateGroupSummary:
    import capo_medialive.types.event_bridge_rule_template_group_summary

    out: __listOfEventBridgeRuleTemplateGroupSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.event_bridge_rule_template_group_summary._deserialize_json(
                item
            )
        )
    return out
