"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyEventSubscriptionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.event_subscription


class ModifyEventSubscriptionResult(TypedDict, closed=True):
    event_subscription: NotRequired[
        "capo_redshift.types.event_subscription.EventSubscription"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyEventSubscriptionResult:
    out: ModifyEventSubscriptionResult = {}  # type: ignore[typeddict-item]
    child_event_subscription = el.find("EventSubscription")
    if child_event_subscription is not None:
        import capo_redshift.types.event_subscription

        out["event_subscription"] = (
            capo_redshift.types.event_subscription._deserialize_query(
                child_event_subscription
            )
        )
    return out
