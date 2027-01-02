"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeSubscriptionFiltersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.next_token
    import capo_cloudwatch_logs.types.subscription_filters


class DescribeSubscriptionFiltersResponse(TypedDict, closed=True):
    subscription_filters: NotRequired[
        "capo_cloudwatch_logs.types.subscription_filters.SubscriptionFilters"
    ]
    """<p>The subscription filters.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSubscriptionFiltersResponse:
    out: DescribeSubscriptionFiltersResponse = {}  # type: ignore[typeddict-item]
    if data.get("subscriptionFilters") is not None:
        import capo_cloudwatch_logs.types.subscription_filters

        out["subscription_filters"] = (
            capo_cloudwatch_logs.types.subscription_filters._deserialize_aws_json_1_1(
                data["subscriptionFilters"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
