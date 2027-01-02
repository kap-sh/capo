"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunGate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.gate_bound
    import capo_cloudwatchomni.types.run_metric


class RunGate(TypedDict, closed=True):
    metric: "capo_cloudwatchomni.types.run_metric.RunMetric"
    """The metric the gate measures over the run's cases."""
    bound: NotRequired["capo_cloudwatchomni.types.gate_bound.GateBound"]
    """The bound the metric must meet for the gate to hold. Required for every metric except regressedScores, which takes no bound (RULE_BOUND_INVALID if it has one, FIELD_REQUIRED if another metric has none)."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RunGate) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.run_metric

    out["metric"] = capo_cloudwatchomni.types.run_metric._serialize_cbor(
        value["metric"]
    )
    if "bound" in value:
        import capo_cloudwatchomni.types.gate_bound

        out["bound"] = capo_cloudwatchomni.types.gate_bound._serialize_cbor(
            value["bound"]
        )
    return out


def _deserialize_cbor(data: dict) -> RunGate:
    out: RunGate = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        import capo_cloudwatchomni.types.run_metric

        out["metric"] = capo_cloudwatchomni.types.run_metric._deserialize_cbor(
            data["metric"]
        )
    else:
        out["metric"] = {"$unknown": {"name": ""}}
    if data.get("bound") is not None:
        import capo_cloudwatchomni.types.gate_bound

        out["bound"] = capo_cloudwatchomni.types.gate_bound._deserialize_cbor(
            data["bound"]
        )
    return out
