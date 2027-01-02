"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeUsageReportSubscriptionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string
    import capo_appstream.types.usage_report_subscription_list


class DescribeUsageReportSubscriptionsResult(TypedDict, closed=True):
    usage_report_subscriptions: NotRequired[
        "capo_appstream.types.usage_report_subscription_list.UsageReportSubscriptionList"
    ]
    """<p>Information about the usage report subscription.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeUsageReportSubscriptionsResult:
    out: DescribeUsageReportSubscriptionsResult = {}  # type: ignore[typeddict-item]
    if data.get("UsageReportSubscriptions") is not None:
        import capo_appstream.types.usage_report_subscription_list

        out["usage_report_subscriptions"] = (
            capo_appstream.types.usage_report_subscription_list._deserialize_aws_json_1_1(
                data["UsageReportSubscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeUsageReportSubscriptionsResult:
    out: DescribeUsageReportSubscriptionsResult = {}  # type: ignore[typeddict-item]
    if data.get("UsageReportSubscriptions") is not None:
        import capo_appstream.types.usage_report_subscription_list

        out["usage_report_subscriptions"] = (
            capo_appstream.types.usage_report_subscription_list._deserialize_cbor(
                data["UsageReportSubscriptions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
