"""Generated from Smithy shape ``com.amazonaws.lightsail#MetricDatapoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.double
    import capo_lightsail.types.metric_unit
    import capo_lightsail.types.timestamp


class MetricDatapoint(TypedDict, closed=True):
    average: NotRequired["capo_lightsail.types.double.double"]
    """<p>The average.</p>"""
    maximum: NotRequired["capo_lightsail.types.double.double"]
    """<p>The maximum.</p>"""
    minimum: NotRequired["capo_lightsail.types.double.double"]
    """<p>The minimum.</p>"""
    sample_count: NotRequired["capo_lightsail.types.double.double"]
    """<p>The sample count.</p>"""
    sum: NotRequired["capo_lightsail.types.double.double"]
    """<p>The sum.</p>"""
    timestamp: NotRequired["capo_lightsail.types.timestamp.timestamp"]
    """<p>The timestamp (<code>1479816991.349</code>).</p>"""
    unit: NotRequired["capo_lightsail.types.metric_unit.MetricUnit"]
    """<p>The unit. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricDatapoint:
    out: MetricDatapoint = {}  # type: ignore[typeddict-item]
    if data.get("average") is not None:
        out["average"] = float(data["average"])
    if data.get("maximum") is not None:
        out["maximum"] = float(data["maximum"])
    if data.get("minimum") is not None:
        out["minimum"] = float(data["minimum"])
    if data.get("sampleCount") is not None:
        out["sample_count"] = float(data["sampleCount"])
    if data.get("sum") is not None:
        out["sum"] = float(data["sum"])
    if data.get("timestamp") is not None:
        import capo_lightsail.types.timestamp

        out["timestamp"] = capo_lightsail.types.timestamp._deserialize_aws_json_1_1(
            data["timestamp"]
        )
    if data.get("unit") is not None:
        import capo_lightsail.types.metric_unit

        out["unit"] = capo_lightsail.types.metric_unit._deserialize_aws_json_1_1(
            data["unit"]
        )
    return out
