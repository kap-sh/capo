"""Generated from Smithy shape ``com.amazonaws.docdb#EventSubscriptionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.event_subscriptions_list
    import capo_docdb.types.string


class EventSubscriptionsMessage(TypedDict, closed=True):
    marker: NotRequired["capo_docdb.types.string.String"]
    """<p>An optional pagination token provided by a previous request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    event_subscriptions_list: NotRequired[
        "capo_docdb.types.event_subscriptions_list.EventSubscriptionsList"
    ]
    """<p>A list of event subscriptions.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventSubscriptionsMessage:
    out: EventSubscriptionsMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_event_subscriptions_list = el.find("EventSubscriptionsList")
    if child_event_subscriptions_list is not None:
        import capo_docdb.types.event_subscriptions_list

        out["event_subscriptions_list"] = (
            capo_docdb.types.event_subscriptions_list._deserialize_query(
                child_event_subscriptions_list
            )
        )
    return out
