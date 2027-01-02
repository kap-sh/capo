"""Generated from Smithy shape ``com.amazonaws.medialive#ListEventBridgeRuleTemplateGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_event_bridge_rule_template_group_summary
    import capo_medialive.types.__string_min1_max2048


class ListEventBridgeRuleTemplateGroupsResponse(TypedDict, closed=True):
    event_bridge_rule_template_groups: NotRequired[
        "capo_medialive.types.__list_of_event_bridge_rule_template_group_summary.__listOfEventBridgeRuleTemplateGroupSummary"
    ]
    next_token: NotRequired[
        "capo_medialive.types.__string_min1_max2048.__stringMin1Max2048"
    ]
    """A token used to retrieve the next set of results in paginated list responses."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListEventBridgeRuleTemplateGroupsResponse:
    out: ListEventBridgeRuleTemplateGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventBridgeRuleTemplateGroups") is not None:
        import capo_medialive.types.__list_of_event_bridge_rule_template_group_summary

        out["event_bridge_rule_template_groups"] = (
            capo_medialive.types.__list_of_event_bridge_rule_template_group_summary._deserialize_json(
                data["eventBridgeRuleTemplateGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
