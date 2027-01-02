"""Generated from Smithy shape ``com.amazonaws.appstream#UsageReportSubscriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.usage_report_subscription

UsageReportSubscriptionList: TypeAlias = list[
    "capo_appstream.types.usage_report_subscription.UsageReportSubscription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UsageReportSubscriptionList:
    import capo_appstream.types.usage_report_subscription

    out: UsageReportSubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.usage_report_subscription._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UsageReportSubscriptionList:
    import capo_appstream.types.usage_report_subscription

    out: UsageReportSubscriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.usage_report_subscription._deserialize_cbor(item)
        )
    return out
