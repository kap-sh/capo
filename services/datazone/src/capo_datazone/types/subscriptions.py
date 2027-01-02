"""Generated from Smithy shape ``com.amazonaws.datazone#Subscriptions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.subscription_summary

Subscriptions: TypeAlias = list[
    "capo_datazone.types.subscription_summary.SubscriptionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Subscriptions:
    import capo_datazone.types.subscription_summary

    out: Subscriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.subscription_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: Subscriptions) -> list[Any]:
    import capo_datazone.types.subscription_summary

    return [
        capo_datazone.types.subscription_summary._redact_sensitive(item)
        for item in value
    ]
