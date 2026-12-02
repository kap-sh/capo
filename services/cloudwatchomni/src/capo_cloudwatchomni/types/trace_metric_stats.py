"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceMetricStats``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_metric_name


class TraceMetricStats(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.trace_metric_name.TraceMetricName"
    """The metric these statistics are for."""
    version: "int"
    """The version of the metric's definition. Two runs' stats are comparable only at equal versions."""
    count: "int"
    """The number of cases with spans that had a value. The statistics are computed over these cases."""
    mean: NotRequired["float"]
    """The mean across the cases. Absent when count is 0."""
    p50: NotRequired["float"]
    """The median across the cases. Absent when count is 0."""
    p90: NotRequired["float"]
    """The 90th percentile across the cases. Absent when count is 0."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceMetricStats) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.trace_metric_name

    out["name"] = capo_cloudwatchomni.types.trace_metric_name.serialize_cbor(
        value["name"]
    )
    out["version"] = value["version"]
    out["count"] = value["count"]
    if "mean" in value:
        out["mean"] = value["mean"]
    if "p50" in value:
        out["p50"] = value["p50"]
    if "p90" in value:
        out["p90"] = value["p90"]
    return out


def deserialize_cbor(data: dict) -> TraceMetricStats:
    out: TraceMetricStats = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_cloudwatchomni.types.trace_metric_name

        out["name"] = capo_cloudwatchomni.types.trace_metric_name.deserialize_cbor(
            data["name"]
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_cloudwatchomni.types.trace_metric_name.TraceMetricName", ""
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    if data.get("mean") is not None:
        out["mean"] = float(data["mean"])
    if data.get("p50") is not None:
        out["p50"] = float(data["p50"])
    if data.get("p90") is not None:
        out["p90"] = float(data["p90"])
    return out
