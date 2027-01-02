"""Generated from Smithy shape ``com.amazonaws.autoscaling#ScheduledActionsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.scheduled_update_group_actions
    import capo_auto_scaling.types.xml_string


class ScheduledActionsType(TypedDict, closed=True):
    scheduled_update_group_actions: NotRequired[
        "capo_auto_scaling.types.scheduled_update_group_actions.ScheduledUpdateGroupActions"
    ]
    """<p>The scheduled actions.</p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the <code>NextToken</code> value when requesting the next set of items. This value is null when there are no more items to return.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ScheduledActionsType:
    out: ScheduledActionsType = {}  # type: ignore[typeddict-item]
    child_scheduled_update_group_actions = el.find("ScheduledUpdateGroupActions")
    if child_scheduled_update_group_actions is not None:
        import capo_auto_scaling.types.scheduled_update_group_actions

        out["scheduled_update_group_actions"] = (
            capo_auto_scaling.types.scheduled_update_group_actions._deserialize_query(
                child_scheduled_update_group_actions
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
