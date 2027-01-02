"""Generated from Smithy shape ``com.amazonaws.cloudtrail#PutInsightSelectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.event_data_store_arn
    import capo_cloudtrail.types.insight_selectors
    import capo_cloudtrail.types.string


class PutInsightSelectorsResponse(TypedDict, closed=True):
    trail_arn: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of a trail for which you want to change or add Insights selectors.</p>"""
    insight_selectors: NotRequired[
        "capo_cloudtrail.types.insight_selectors.InsightSelectors"
    ]
    """<p>Contains the Insights types you want to log on a specific category of events in a trail or event data store. <code>ApiCallRateInsight</code> and <code>ApiErrorRateInsight</code> are valid Insight types.The EventCategory field can specify <code>Management</code> or <code>Data</code> events or both. For event data store, you can only log Insights for management events only.</p>"""
    event_data_store_arn: NotRequired[
        "capo_cloudtrail.types.event_data_store_arn.EventDataStoreArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the source event data store for which you want to change or add Insights selectors.</p>"""
    insights_destination: NotRequired[
        "capo_cloudtrail.types.event_data_store_arn.EventDataStoreArn"
    ]
    """<p> The ARN of the destination event data store that logs Insights events. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutInsightSelectorsResponse:
    out: PutInsightSelectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrailARN") is not None:
        out["trail_arn"] = data["TrailARN"]
    if data.get("InsightSelectors") is not None:
        import capo_cloudtrail.types.insight_selectors

        out["insight_selectors"] = (
            capo_cloudtrail.types.insight_selectors._deserialize_aws_json_1_1(
                data["InsightSelectors"]
            )
        )
    if data.get("EventDataStoreArn") is not None:
        out["event_data_store_arn"] = data["EventDataStoreArn"]
    if data.get("InsightsDestination") is not None:
        out["insights_destination"] = data["InsightsDestination"]
    return out
