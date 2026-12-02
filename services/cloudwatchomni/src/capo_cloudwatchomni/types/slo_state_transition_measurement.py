"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloStateTransitionMeasurement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_error_budget


class SloStateTransitionMeasurement(TypedDict, closed=True):
    attainment: NotRequired["float"]
    """The percentage of good events or good periods over the window, from 0 to 100."""
    error_budget_consumed_ratio: NotRequired["float"]
    """The share of the error budget consumed. Greater than 1 when the state is CRITICAL."""
    error_budget: NotRequired[
        "capo_cloudwatchomni.types.slo_error_budget.SloErrorBudget"
    ]
    """The error budget allowed and consumed over the window so far."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloStateTransitionMeasurement) -> dict:
    out: dict = {}
    if "attainment" in value:
        out["attainment"] = value["attainment"]
    if "error_budget_consumed_ratio" in value:
        out["errorBudgetConsumedRatio"] = value["error_budget_consumed_ratio"]
    if "error_budget" in value:
        import capo_cloudwatchomni.types.slo_error_budget

        out["errorBudget"] = capo_cloudwatchomni.types.slo_error_budget.serialize_cbor(
            value["error_budget"]
        )
    return out


def deserialize_cbor(data: dict) -> SloStateTransitionMeasurement:
    out: SloStateTransitionMeasurement = {}  # type: ignore[typeddict-item]
    if data.get("attainment") is not None:
        out["attainment"] = float(data["attainment"])
    if data.get("errorBudgetConsumedRatio") is not None:
        out["error_budget_consumed_ratio"] = float(data["errorBudgetConsumedRatio"])
    if data.get("errorBudget") is not None:
        import capo_cloudwatchomni.types.slo_error_budget

        out["error_budget"] = (
            capo_cloudwatchomni.types.slo_error_budget.deserialize_cbor(
                data["errorBudget"]
            )
        )
    return out
