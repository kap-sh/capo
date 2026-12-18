"""Generated from Smithy shape ``com.amazonaws.iot#ListMetricValuesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.behavior_metric
    import capo_iot.types.device_defender_thing_name
    import capo_iot.types.dimension_name
    import capo_iot.types.dimension_value_operator
    import capo_iot.types.max_results
    import capo_iot.types.next_token
    import capo_iot.types.timestamp


class ListMetricValuesRequest(TypedDict, closed=True):
    thing_name: "capo_iot.types.device_defender_thing_name.DeviceDefenderThingName"
    """<p>The name of the thing for which security profile metric values are returned.</p>"""
    metric_name: "capo_iot.types.behavior_metric.BehaviorMetric"
    """<p>The name of the security profile metric for which values are returned.</p>"""
    dimension_name: NotRequired["capo_iot.types.dimension_name.DimensionName"]
    """<p>The dimension name.</p>"""
    dimension_value_operator: NotRequired[
        "capo_iot.types.dimension_value_operator.DimensionValueOperator"
    ]
    """<p>The dimension value operator.</p>"""
    start_time: "capo_iot.types.timestamp.Timestamp"
    """<p>The start of the time period for which metric values are returned.</p>"""
    end_time: "capo_iot.types.timestamp.Timestamp"
    """<p>The end of the time period for which metric values are returned.</p>"""
    max_results: NotRequired["capo_iot.types.max_results.MaxResults"]
    """<p>The maximum number of results to return at one time.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListMetricValuesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMetricValuesRequest:
    out: ListMetricValuesRequest = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    else:
        out["thing_name"] = ""
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    else:
        out["metric_name"] = ""
    if data.get("dimensionName") is not None:
        out["dimension_name"] = data["dimensionName"]
    if data.get("dimensionValueOperator") is not None:
        import capo_iot.types.dimension_value_operator

        out["dimension_value_operator"] = (
            capo_iot.types.dimension_value_operator.deserialize_json(
                data["dimensionValueOperator"]
            )
        )
    if data.get("startTime") is not None:
        import capo_iot.types.timestamp

        out["start_time"] = capo_iot.types.timestamp.deserialize_json(data["startTime"])
    else:
        import datetime

        out["start_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endTime") is not None:
        import capo_iot.types.timestamp

        out["end_time"] = capo_iot.types.timestamp.deserialize_json(data["endTime"])
    else:
        import datetime

        out["end_time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
