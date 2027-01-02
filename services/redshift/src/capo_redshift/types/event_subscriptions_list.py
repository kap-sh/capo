"""Generated from Smithy shape ``com.amazonaws.redshift#EventSubscriptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.event_subscription

EventSubscriptionsList: TypeAlias = list[
    "capo_redshift.types.event_subscription.EventSubscription"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EventSubscriptionsList:
    import capo_redshift.types.event_subscription

    out: EventSubscriptionsList = []
    for child in el.findall("EventSubscription"):
        out.append(capo_redshift.types.event_subscription._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EventSubscriptionsList:
    import capo_redshift.types.event_subscription

    out: EventSubscriptionsList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.event_subscription._deserialize_query(child))
    return out
