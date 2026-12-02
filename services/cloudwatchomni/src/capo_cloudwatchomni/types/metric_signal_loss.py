"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricSignalLoss``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class MetricSignalLoss(TypedDict, closed=True):
    last_reported_at: NotRequired["datetime.datetime"]
    """When the metric last reported a value."""
    missing_minutes: NotRequired["int"]
    """Minutes with no data as of this occurrence."""
    last_value: NotRequired["float"]
    """The last value reported before the gap."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MetricSignalLoss) -> dict:
    out: dict = {}
    if "last_reported_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["lastReportedAt"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["last_reported_at"]
            )
        )
    if "missing_minutes" in value:
        out["missingMinutes"] = value["missing_minutes"]
    if "last_value" in value:
        out["lastValue"] = value["last_value"]
    return out


def deserialize_cbor(data: dict) -> MetricSignalLoss:
    out: MetricSignalLoss = {}  # type: ignore[typeddict-item]
    if data.get("lastReportedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["last_reported_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["lastReportedAt"]
            )
        )
    if data.get("missingMinutes") is not None:
        out["missing_minutes"] = data["missingMinutes"]
    if data.get("lastValue") is not None:
        out["last_value"] = float(data["lastValue"])
    return out
