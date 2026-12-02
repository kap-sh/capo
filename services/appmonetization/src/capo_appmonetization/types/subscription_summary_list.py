"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.subscription_summary

SubscriptionSummaryList: TypeAlias = list[
    "capo_appmonetization.types.subscription_summary.SubscriptionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionSummaryList) -> list:
    import capo_appmonetization.types.subscription_summary

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.subscription_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> SubscriptionSummaryList:
    import capo_appmonetization.types.subscription_summary

    out: SubscriptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appmonetization.types.subscription_summary.deserialize_json(item)
        )
    return out
