"""Generated from Smithy shape ``com.amazonaws.connect#GetContactMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.contact_id
    import capo_connect.types.contact_metric_results


class GetContactMetricsResponse(TypedDict, closed=True):
    metric_results: NotRequired[
        "capo_connect.types.contact_metric_results.ContactMetricResults"
    ]
    """<p>A list of metric results containing the calculated values for each requested metric. Each result includes the metric name and its corresponding value. For example, POSITION_IN_QUEUE returns a numeric value representing the contact's position in queue, and ESTIMATED_WAIT_TIME returns the predicted wait time in seconds.</p>"""
    id: NotRequired["capo_connect.types.contact_id.ContactId"]
    """<p>The unique identifier of the contact for which metrics were retrieved. This matches the ContactId provided in the request.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The ARN of the contact for which metrics were retrieved.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetContactMetricsResponse:
    out: GetContactMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetricResults") is not None:
        import capo_connect.types.contact_metric_results

        out["metric_results"] = (
            capo_connect.types.contact_metric_results._deserialize_json(
                data["MetricResults"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
