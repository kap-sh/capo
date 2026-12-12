"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#DataSubscriptionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_analytics.types.data_subscription_summary

DataSubscriptionSummaryList: TypeAlias = list[
    "capo_partnercentral_analytics.types.data_subscription_summary.DataSubscriptionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: DataSubscriptionSummaryList) -> list:
    import capo_partnercentral_analytics.types.data_subscription_summary

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_analytics.types.data_subscription_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> DataSubscriptionSummaryList:
    import capo_partnercentral_analytics.types.data_subscription_summary

    out: DataSubscriptionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_analytics.types.data_subscription_summary.deserialize_json(
                item
            )
        )
    return out
