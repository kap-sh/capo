"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricSignalOnset``."""

from typing_extensions import NotRequired, TypedDict


class MetricSignalOnset(TypedDict, closed=True):
    first_value: NotRequired["float"]
    """The first value reported after the gap."""
    absent_minutes: NotRequired["int"]
    """Minutes the metric was absent before it returned."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MetricSignalOnset) -> dict:
    out: dict = {}
    if "first_value" in value:
        out["firstValue"] = value["first_value"]
    if "absent_minutes" in value:
        out["absentMinutes"] = value["absent_minutes"]
    return out


def deserialize_cbor(data: dict) -> MetricSignalOnset:
    out: MetricSignalOnset = {}  # type: ignore[typeddict-item]
    if data.get("firstValue") is not None:
        out["first_value"] = float(data["firstValue"])
    if data.get("absentMinutes") is not None:
        out["absent_minutes"] = data["absentMinutes"]
    return out
