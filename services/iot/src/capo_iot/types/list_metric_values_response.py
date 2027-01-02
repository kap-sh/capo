"""Generated from Smithy shape ``com.amazonaws.iot#ListMetricValuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.metric_datum_list
    import capo_iot.types.next_token


class ListMetricValuesResponse(TypedDict, closed=True):
    metric_datum_list: NotRequired["capo_iot.types.metric_datum_list.MetricDatumList"]
    """<p>The data the thing reports for the metric during the specified time period.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMetricValuesResponse:
    out: ListMetricValuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricDatumList") is not None:
        import capo_iot.types.metric_datum_list

        out["metric_datum_list"] = capo_iot.types.metric_datum_list._deserialize_json(
            data["metricDatumList"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
