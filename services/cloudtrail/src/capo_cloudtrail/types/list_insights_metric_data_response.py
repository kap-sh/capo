"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListInsightsMetricDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.error_code
    import capo_cloudtrail.types.event_name
    import capo_cloudtrail.types.event_source
    import capo_cloudtrail.types.insight_type
    import capo_cloudtrail.types.insights_metric_next_token
    import capo_cloudtrail.types.insights_metric_values
    import capo_cloudtrail.types.string
    import capo_cloudtrail.types.timestamps


class ListInsightsMetricDataResponse(TypedDict, closed=True):
    trail_arn: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Specifies the ARN of the trail. This is only returned when Insights is enabled on a trail logging data events. </p>"""
    event_source: NotRequired["capo_cloudtrail.types.event_source.EventSource"]
    """<p>The Amazon Web Services service to which the request was made, such as <code>iam.amazonaws.com</code> or <code>s3.amazonaws.com</code>.</p>"""
    event_name: NotRequired["capo_cloudtrail.types.event_name.EventName"]
    """<p>The name of the event, typically the Amazon Web Services API on which unusual levels of activity were recorded.</p>"""
    insight_type: NotRequired["capo_cloudtrail.types.insight_type.InsightType"]
    """<p>The type of CloudTrail Insights event, which is either <code>ApiCallRateInsight</code> or <code>ApiErrorRateInsight</code>. The <code>ApiCallRateInsight</code> Insights type analyzes write-only management API calls that are aggregated per minute against a baseline API call volume. The <code>ApiErrorRateInsight</code> Insights type analyzes management API calls that result in error codes.</p>"""
    error_code: NotRequired["capo_cloudtrail.types.error_code.ErrorCode"]
    """<p>Only returned if <code>InsightType</code> parameter was set to <code>ApiErrorRateInsight</code>.</p> <p>If returning metrics for the <code>ApiErrorRateInsight</code> Insights type, this is the error to retrieve data for. For example, <code>AccessDenied</code>.</p>"""
    timestamps: NotRequired["capo_cloudtrail.types.timestamps.Timestamps"]
    """<p>List of timestamps at intervals corresponding to the specified time period.</p>"""
    values: NotRequired[
        "capo_cloudtrail.types.insights_metric_values.InsightsMetricValues"
    ]
    """<p>List of values representing the API call rate or error rate at each timestamp. The number of values is equal to the number of timestamps.</p>"""
    next_token: NotRequired[
        "capo_cloudtrail.types.insights_metric_next_token.InsightsMetricNextToken"
    ]
    """<p>Only returned if the full results could not be returned in a single query. You can set the <code>NextToken</code> parameter in the next request to this value to continue retrieval.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInsightsMetricDataResponse:
    out: ListInsightsMetricDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrailARN") is not None:
        out["trail_arn"] = data["TrailARN"]
    if data.get("EventSource") is not None:
        out["event_source"] = data["EventSource"]
    if data.get("EventName") is not None:
        out["event_name"] = data["EventName"]
    if data.get("InsightType") is not None:
        import capo_cloudtrail.types.insight_type

        out["insight_type"] = (
            capo_cloudtrail.types.insight_type._deserialize_aws_json_1_1(
                data["InsightType"]
            )
        )
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Timestamps") is not None:
        import capo_cloudtrail.types.timestamps

        out["timestamps"] = capo_cloudtrail.types.timestamps._deserialize_aws_json_1_1(
            data["Timestamps"]
        )
    if data.get("Values") is not None:
        import capo_cloudtrail.types.insights_metric_values

        out["values"] = (
            capo_cloudtrail.types.insights_metric_values._deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
