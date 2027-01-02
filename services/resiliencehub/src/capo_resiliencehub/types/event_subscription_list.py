"""Generated from Smithy shape ``com.amazonaws.resiliencehub#EventSubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.event_subscription

EventSubscriptionList: TypeAlias = list[
    "capo_resiliencehub.types.event_subscription.EventSubscription"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EventSubscriptionList) -> list:
    import capo_resiliencehub.types.event_subscription

    out: list = []
    for item in value:
        out.append(capo_resiliencehub.types.event_subscription._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EventSubscriptionList:
    import capo_resiliencehub.types.event_subscription

    out: EventSubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.event_subscription._deserialize_json(item))
    return out
