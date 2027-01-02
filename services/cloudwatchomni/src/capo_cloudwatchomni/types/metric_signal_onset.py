"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricSignalOnset``."""

from typing_extensions import NotRequired, TypedDict


class MetricSignalOnset(TypedDict, closed=True):
    first_value: NotRequired["float"]
    """The first value reported after the gap."""
    absent_minutes: NotRequired["int"]
    """Minutes the metric was absent before it returned."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> MetricSignalOnset:
    out: MetricSignalOnset = {}  # type: ignore[typeddict-item]
    if data.get("firstValue") is not None:
        out["first_value"] = float(data["firstValue"])
    if data.get("absentMinutes") is not None:
        out["absent_minutes"] = data["absentMinutes"]
    return out
