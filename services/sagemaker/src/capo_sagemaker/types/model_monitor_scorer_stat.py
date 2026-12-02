"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorScorerStat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_evaluator_arn
    import capo_sagemaker.types.model_monitor_execution_count
    import capo_sagemaker.types.string


class ModelMonitorScorerStat(TypedDict, closed=True):
    evaluator_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_evaluator_arn.ModelMonitorEvaluatorArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the evaluator.</p>"""
    scorer_invocations_run: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of scorer invocations that ran.</p>"""
    scorer_invocations_succeeded: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of scorer invocations that succeeded.</p>"""
    scorer_invocations_failed: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of scorer invocations that failed.</p>"""
    failure_kind: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The kind of failure, if the scorer's invocations failed.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorScorerStat) -> dict:
    out: dict = {}
    if "evaluator_arn" in value:
        out["EvaluatorArn"] = value["evaluator_arn"]
    if "scorer_invocations_run" in value:
        out["ScorerInvocationsRun"] = value["scorer_invocations_run"]
    if "scorer_invocations_succeeded" in value:
        out["ScorerInvocationsSucceeded"] = value["scorer_invocations_succeeded"]
    if "scorer_invocations_failed" in value:
        out["ScorerInvocationsFailed"] = value["scorer_invocations_failed"]
    if "failure_kind" in value:
        out["FailureKind"] = value["failure_kind"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ModelMonitorScorerStat:
    out: ModelMonitorScorerStat = {}  # type: ignore[typeddict-item]
    if data.get("EvaluatorArn") is not None:
        out["evaluator_arn"] = data["EvaluatorArn"]
    if data.get("ScorerInvocationsRun") is not None:
        out["scorer_invocations_run"] = data["ScorerInvocationsRun"]
    if data.get("ScorerInvocationsSucceeded") is not None:
        out["scorer_invocations_succeeded"] = data["ScorerInvocationsSucceeded"]
    if data.get("ScorerInvocationsFailed") is not None:
        out["scorer_invocations_failed"] = data["ScorerInvocationsFailed"]
    if data.get("FailureKind") is not None:
        out["failure_kind"] = data["FailureKind"]
    return out
