"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloObjective``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_time_window


class SloObjective(TypedDict, closed=True):
    target: "float"
    """The target attainment as a percentage, greater than 0 and less than 100, with at most three decimal places. For example, 99.9."""
    warning_budget_consumed_ratio: NotRequired["float"]
    """The share of the error budget consumed at which the SLO enters the WARNING state, greater than 0 and less than 1. There is no default: when absent, the SLO is never WARNING."""
    time_window: "capo_cloudwatchomni.types.slo_time_window.SloTimeWindow"
    """The window the target is measured over. Together with the target it defines the error budget."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloObjective) -> dict:
    out: dict = {}
    out["target"] = value["target"]
    if "warning_budget_consumed_ratio" in value:
        out["warningBudgetConsumedRatio"] = value["warning_budget_consumed_ratio"]
    import capo_cloudwatchomni.types.slo_time_window

    out["timeWindow"] = capo_cloudwatchomni.types.slo_time_window._serialize_cbor(
        value["time_window"]
    )
    return out


def _deserialize_cbor(data: dict) -> SloObjective:
    out: SloObjective = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        out["target"] = float(data["target"])
    else:
        out["target"] = 0.0
    if data.get("warningBudgetConsumedRatio") is not None:
        out["warning_budget_consumed_ratio"] = float(data["warningBudgetConsumedRatio"])
    if data.get("timeWindow") is not None:
        import capo_cloudwatchomni.types.slo_time_window

        out["time_window"] = (
            capo_cloudwatchomni.types.slo_time_window._deserialize_cbor(
                data["timeWindow"]
            )
        )
    else:
        out["time_window"] = {"$unknown": {"name": ""}}
    return out
