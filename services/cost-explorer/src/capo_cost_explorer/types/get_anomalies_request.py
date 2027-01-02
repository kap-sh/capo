"""Generated from Smithy shape ``com.amazonaws.costexplorer#GetAnomaliesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.anomaly_date_interval
    import capo_cost_explorer.types.anomaly_feedback_type
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.page_size
    import capo_cost_explorer.types.total_impact_filter


class GetAnomaliesRequest(TypedDict, closed=True):
    monitor_arn: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>Retrieves all of the cost anomalies detected for a specific cost anomaly monitor Amazon Resource Name (ARN). </p>"""
    date_interval: "capo_cost_explorer.types.anomaly_date_interval.AnomalyDateInterval"
    """<p>Assigns the start and end dates for retrieving cost anomalies. The returned anomaly object will have an <code>AnomalyEndDate</code> in the specified time range. </p>"""
    feedback: NotRequired[
        "capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType"
    ]
    """<p>Filters anomaly results by the feedback field on the anomaly object. </p>"""
    total_impact: NotRequired[
        "capo_cost_explorer.types.total_impact_filter.TotalImpactFilter"
    ]
    """<p>Filters anomaly results by the total impact field on the anomaly object. For example, you can filter anomalies <code>GREATER_THAN 200.00</code> to retrieve anomalies, with an estimated dollar impact greater than 200. </p>"""
    next_page_token: NotRequired[
        "capo_cost_explorer.types.next_page_token.NextPageToken"
    ]
    """<p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>"""
    max_results: NotRequired["capo_cost_explorer.types.page_size.PageSize"]
    """<p>The number of entries a paginated response contains. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAnomaliesRequest) -> dict:
    out: dict = {}
    if "monitor_arn" in value:
        out["MonitorArn"] = value["monitor_arn"]
    import capo_cost_explorer.types.anomaly_date_interval

    out["DateInterval"] = (
        capo_cost_explorer.types.anomaly_date_interval._serialize_aws_json_1_1(
            value["date_interval"]
        )
    )
    if "feedback" in value:
        import capo_cost_explorer.types.anomaly_feedback_type

        out["Feedback"] = (
            capo_cost_explorer.types.anomaly_feedback_type._serialize_aws_json_1_1(
                value["feedback"]
            )
        )
    if "total_impact" in value:
        import capo_cost_explorer.types.total_impact_filter

        out["TotalImpact"] = (
            capo_cost_explorer.types.total_impact_filter._serialize_aws_json_1_1(
                value["total_impact"]
            )
        )
    if "next_page_token" in value:
        out["NextPageToken"] = value["next_page_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
