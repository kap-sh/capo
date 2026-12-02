"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportBurnRate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class SloReportBurnRate(TypedDict, closed=True):
    window_minutes: "int"
    """The window actually used, in minutes: the requested window, shortened to the time the SLO's current SLI took effect when it reaches back before it."""
    value: NotRequired["float"]
    """The rate of budget spend over the window. 1 means on pace to use exactly the budget over the SLO's window. Absent when there was no traffic in it."""
    estimated_exhaustion_time: NotRequired["datetime.datetime"]
    """When the error budget runs out if this burn rate continues. A projection, not a guarantee. Absent when the budget is used up or the rate does not exhaust it before the window ends."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReportBurnRate) -> dict:
    out: dict = {}
    out["windowMinutes"] = value["window_minutes"]
    if "value" in value:
        out["value"] = value["value"]
    if "estimated_exhaustion_time" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["estimatedExhaustionTime"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["estimated_exhaustion_time"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> SloReportBurnRate:
    out: SloReportBurnRate = {}  # type: ignore[typeddict-item]
    if data.get("windowMinutes") is not None:
        out["window_minutes"] = data["windowMinutes"]
    else:
        out["window_minutes"] = 0
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    if data.get("estimatedExhaustionTime") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["estimated_exhaustion_time"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["estimatedExhaustionTime"]
            )
        )
    return out
