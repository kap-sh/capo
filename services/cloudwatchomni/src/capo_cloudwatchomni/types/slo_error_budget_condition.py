"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloErrorBudgetCondition``."""

from typing_extensions import NotRequired, TypedDict


class SloErrorBudgetCondition(TypedDict, closed=True):
    warning_threshold: NotRequired["float"]
    """The alert is WARNING when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1."""
    critical_threshold: NotRequired["float"]
    """The alert is CRITICAL when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1, and greater than warningThreshold when both are set."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloErrorBudgetCondition) -> dict:
    out: dict = {}
    if "warning_threshold" in value:
        out["warningThreshold"] = value["warning_threshold"]
    if "critical_threshold" in value:
        out["criticalThreshold"] = value["critical_threshold"]
    return out


def _deserialize_cbor(data: dict) -> SloErrorBudgetCondition:
    out: SloErrorBudgetCondition = {}  # type: ignore[typeddict-item]
    if data.get("warningThreshold") is not None:
        out["warning_threshold"] = float(data["warningThreshold"])
    if data.get("criticalThreshold") is not None:
        out["critical_threshold"] = float(data["criticalThreshold"])
    return out
