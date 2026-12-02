"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#VerdictCheck``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_count_list
    import capo_cloudwatchomni.types.gate_bound
    import capo_cloudwatchomni.types.run_metric


class VerdictCheck(TypedDict, closed=True):
    metric: "capo_cloudwatchomni.types.run_metric.RunMetric"
    """The gate's metric."""
    bound: NotRequired["capo_cloudwatchomni.types.gate_bound.GateBound"]
    """The gate's bound. Absent for regressedScores, which takes none."""
    observed: NotRequired["float"]
    """The metric's value for this run."""
    control_observed: NotRequired["float"]
    """The control's value of the metric. Present for vsControl checks."""
    delta: NotRequired["float"]
    """The change from the control, in the bound's mode, signed so that positive is better. Absent when the change is not finite, such as in RATIO mode against a control value of 0."""
    passed: "bool"
    """Whether the gate held."""
    decisive: "bool"
    """Whether this check decided a FAILED verdict."""
    observed_by_evaluator: NotRequired[
        "capo_cloudwatchomni.types.evaluator_count_list.EvaluatorCountList"
    ]
    """The regressed scores for each evaluator: one entry for each evaluator both runs have on which the target scored at least one case worse than the control. Present only on a regressedScores check, where it's empty when nothing regressed."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VerdictCheck) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.run_metric

    out["metric"] = capo_cloudwatchomni.types.run_metric.serialize_cbor(value["metric"])
    if "bound" in value:
        import capo_cloudwatchomni.types.gate_bound

        out["bound"] = capo_cloudwatchomni.types.gate_bound.serialize_cbor(
            value["bound"]
        )
    if "observed" in value:
        out["observed"] = value["observed"]
    if "control_observed" in value:
        out["controlObserved"] = value["control_observed"]
    if "delta" in value:
        out["delta"] = value["delta"]
    out["passed"] = value["passed"]
    out["decisive"] = value["decisive"]
    if "observed_by_evaluator" in value:
        import capo_cloudwatchomni.types.evaluator_count_list

        out["observedByEvaluator"] = (
            capo_cloudwatchomni.types.evaluator_count_list.serialize_cbor(
                value["observed_by_evaluator"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> VerdictCheck:
    out: VerdictCheck = {}  # type: ignore[typeddict-item]
    if data.get("metric") is not None:
        import capo_cloudwatchomni.types.run_metric

        out["metric"] = capo_cloudwatchomni.types.run_metric.deserialize_cbor(
            data["metric"]
        )
    else:
        out["metric"] = {"$unknown": {"name": ""}}
    if data.get("bound") is not None:
        import capo_cloudwatchomni.types.gate_bound

        out["bound"] = capo_cloudwatchomni.types.gate_bound.deserialize_cbor(
            data["bound"]
        )
    if data.get("observed") is not None:
        out["observed"] = float(data["observed"])
    if data.get("controlObserved") is not None:
        out["control_observed"] = float(data["controlObserved"])
    if data.get("delta") is not None:
        out["delta"] = float(data["delta"])
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    else:
        out["passed"] = False
    if data.get("decisive") is not None:
        out["decisive"] = data["decisive"]
    else:
        out["decisive"] = False
    if data.get("observedByEvaluator") is not None:
        import capo_cloudwatchomni.types.evaluator_count_list

        out["observed_by_evaluator"] = (
            capo_cloudwatchomni.types.evaluator_count_list.deserialize_cbor(
                data["observedByEvaluator"]
            )
        )
    return out
