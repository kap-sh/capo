"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DescribeDeliverySourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.describe_limit
    import capo_cloudwatch_logs.types.filter_resource_arns
    import capo_cloudwatch_logs.types.next_token


class DescribeDeliverySourcesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]
    limit: NotRequired["capo_cloudwatch_logs.types.describe_limit.DescribeLimit"]
    """<p>Optionally specify the maximum number of delivery sources to return in the response.</p>"""
    resource_arns: NotRequired[
        "capo_cloudwatch_logs.types.filter_resource_arns.FilterResourceArns"
    ]
    """<p>An array of Amazon Resource Names (ARNs) that filters the results to delivery sources associated with any specified ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDeliverySourcesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "limit" in value:
        out["limit"] = value["limit"]
    if "resource_arns" in value:
        import capo_cloudwatch_logs.types.filter_resource_arns

        out["resourceArns"] = (
            capo_cloudwatch_logs.types.filter_resource_arns._serialize_aws_json_1_1(
                value["resource_arns"]
            )
        )
    return out
