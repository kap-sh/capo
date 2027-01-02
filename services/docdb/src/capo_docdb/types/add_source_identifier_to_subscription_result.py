"""Generated from Smithy shape ``com.amazonaws.docdb#AddSourceIdentifierToSubscriptionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.event_subscription


class AddSourceIdentifierToSubscriptionResult(TypedDict, closed=True):
    event_subscription: NotRequired[
        "capo_docdb.types.event_subscription.EventSubscription"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AddSourceIdentifierToSubscriptionResult:
    out: AddSourceIdentifierToSubscriptionResult = {}  # type: ignore[typeddict-item]
    child_event_subscription = el.find("EventSubscription")
    if child_event_subscription is not None:
        import capo_docdb.types.event_subscription

        out["event_subscription"] = (
            capo_docdb.types.event_subscription._deserialize_query(
                child_event_subscription
            )
        )
    return out
