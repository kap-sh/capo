"""Generated from Smithy shape ``com.amazonaws.iotdataplane#SubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_data_plane.types.subscription_summary

SubscriptionList: TypeAlias = list[
    "capo_iot_data_plane.types.subscription_summary.SubscriptionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SubscriptionList:
    import capo_iot_data_plane.types.subscription_summary

    out: SubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_data_plane.types.subscription_summary._deserialize_json(item)
        )
    return out
