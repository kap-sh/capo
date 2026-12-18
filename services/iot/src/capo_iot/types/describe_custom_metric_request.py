"""Generated from Smithy shape ``com.amazonaws.iot#DescribeCustomMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.metric_name


class DescribeCustomMetricRequest(TypedDict, closed=True):
    metric_name: "capo_iot.types.metric_name.MetricName"
    """<p> The name of the custom metric. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeCustomMetricRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeCustomMetricRequest:
    out: DescribeCustomMetricRequest = {}  # type: ignore[typeddict-item]
    if data.get("metricName") is not None:
        out["metric_name"] = data["metricName"]
    else:
        out["metric_name"] = ""
    return out
