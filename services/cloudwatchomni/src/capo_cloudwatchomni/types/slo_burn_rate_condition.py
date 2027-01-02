"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloBurnRateCondition``."""

from typing_extensions import NotRequired, TypedDict


class SloBurnRateCondition(TypedDict, closed=True):
    window_minutes: "int"
    """The burn-rate window in multiples of 5 minutes, from 5 through 10080 (7 days)."""
    short_window_minutes: NotRequired["int"]
    """The short window of a pair, in multiples of 5 minutes from 5 through 10080 and shorter than windowMinutes. Omit for a single window. Recommended pairs are 60/5, 360/30, 1440/60 and 4320/360."""
    warning_threshold: NotRequired["float"]
    """The alert is WARNING when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0."""
    critical_threshold: NotRequired["float"]
    """The alert is CRITICAL when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0, and greater than warningThreshold when both are set."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloBurnRateCondition) -> dict:
    out: dict = {}
    out["windowMinutes"] = value["window_minutes"]
    if "short_window_minutes" in value:
        out["shortWindowMinutes"] = value["short_window_minutes"]
    if "warning_threshold" in value:
        out["warningThreshold"] = value["warning_threshold"]
    if "critical_threshold" in value:
        out["criticalThreshold"] = value["critical_threshold"]
    return out


def _deserialize_cbor(data: dict) -> SloBurnRateCondition:
    out: SloBurnRateCondition = {}  # type: ignore[typeddict-item]
    if data.get("windowMinutes") is not None:
        out["window_minutes"] = data["windowMinutes"]
    else:
        out["window_minutes"] = 0
    if data.get("shortWindowMinutes") is not None:
        out["short_window_minutes"] = data["shortWindowMinutes"]
    if data.get("warningThreshold") is not None:
        out["warning_threshold"] = float(data["warningThreshold"])
    if data.get("criticalThreshold") is not None:
        out["critical_threshold"] = float(data["criticalThreshold"])
    return out
