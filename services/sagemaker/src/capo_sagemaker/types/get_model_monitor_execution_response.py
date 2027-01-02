"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetModelMonitorExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_arn
    import capo_sagemaker.types.model_monitor_config_name
    import capo_sagemaker.types.model_monitor_config_version
    import capo_sagemaker.types.model_monitor_criteria_version
    import capo_sagemaker.types.model_monitor_execution_count
    import capo_sagemaker.types.model_monitor_execution_failure_reason
    import capo_sagemaker.types.model_monitor_execution_reason_code
    import capo_sagemaker.types.model_monitor_execution_status
    import capo_sagemaker.types.model_monitor_scorer_count
    import capo_sagemaker.types.model_monitor_scorer_stat_list
    import capo_sagemaker.types.timestamp


class GetModelMonitorExecutionResponse(TypedDict, closed=True):
    model_monitor_config_arn: NotRequired[
        "capo_sagemaker.types.model_monitor_config_arn.ModelMonitorConfigArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the model monitor configuration.</p>"""
    model_monitor_config_name: NotRequired[
        "capo_sagemaker.types.model_monitor_config_name.ModelMonitorConfigName"
    ]
    """<p>The name of the model monitor configuration.</p>"""
    config_version: NotRequired[
        "capo_sagemaker.types.model_monitor_config_version.ModelMonitorConfigVersion"
    ]
    """<p>The version of the model monitor configuration that the execution used.</p>"""
    scheduled_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution was scheduled to run.</p>"""
    started_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution started.</p>"""
    ended_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the execution ended.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_status.ModelMonitorExecutionStatus"
    ]
    """<p>The status of the execution.</p>"""
    failure_reason: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_failure_reason.ModelMonitorExecutionFailureReason"
    ]
    """<p>The reason that the execution failed, if it failed.</p>"""
    reason_code: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_reason_code.ModelMonitorExecutionReasonCode"
    ]
    """<p>The reason that the execution produced no scored result. This field is absent when the execution produced a scored result.</p>"""
    traces_read: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of traces that the execution read.</p>"""
    traces_sampled: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_count.ModelMonitorExecutionCount"
    ]
    """<p>The number of traces that the execution sampled.</p>"""
    scorer_count: NotRequired[
        "capo_sagemaker.types.model_monitor_scorer_count.ModelMonitorScorerCount"
    ]
    """<p>The number of scorers that the execution used.</p>"""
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
    per_scorer: NotRequired[
        "capo_sagemaker.types.model_monitor_scorer_stat_list.ModelMonitorScorerStatList"
    ]
    """<p>The invocation counts for each scorer in the execution.</p>"""
    eval_criteria_version: NotRequired[
        "capo_sagemaker.types.model_monitor_criteria_version.ModelMonitorCriteriaVersion"
    ]
    """<p>The version of the Eval Criteria that the execution used.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetModelMonitorExecutionResponse:
    out: GetModelMonitorExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigArn") is not None:
        out["model_monitor_config_arn"] = data["ModelMonitorConfigArn"]
    if data.get("ModelMonitorConfigName") is not None:
        out["model_monitor_config_name"] = data["ModelMonitorConfigName"]
    if data.get("ConfigVersion") is not None:
        out["config_version"] = data["ConfigVersion"]
    if data.get("ScheduledAt") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["ScheduledAt"]
        )
    if data.get("StartedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["started_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["ended_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndedAt"]
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_monitor_execution_status

        out["status"] = (
            capo_sagemaker.types.model_monitor_execution_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ReasonCode") is not None:
        import capo_sagemaker.types.model_monitor_execution_reason_code

        out["reason_code"] = (
            capo_sagemaker.types.model_monitor_execution_reason_code._deserialize_aws_json_1_1(
                data["ReasonCode"]
            )
        )
    if data.get("TracesRead") is not None:
        out["traces_read"] = data["TracesRead"]
    if data.get("TracesSampled") is not None:
        out["traces_sampled"] = data["TracesSampled"]
    if data.get("ScorerCount") is not None:
        out["scorer_count"] = data["ScorerCount"]
    if data.get("ScorerInvocationsRun") is not None:
        out["scorer_invocations_run"] = data["ScorerInvocationsRun"]
    if data.get("ScorerInvocationsSucceeded") is not None:
        out["scorer_invocations_succeeded"] = data["ScorerInvocationsSucceeded"]
    if data.get("ScorerInvocationsFailed") is not None:
        out["scorer_invocations_failed"] = data["ScorerInvocationsFailed"]
    if data.get("PerScorer") is not None:
        import capo_sagemaker.types.model_monitor_scorer_stat_list

        out["per_scorer"] = (
            capo_sagemaker.types.model_monitor_scorer_stat_list._deserialize_aws_json_1_1(
                data["PerScorer"]
            )
        )
    if data.get("EvalCriteriaVersion") is not None:
        out["eval_criteria_version"] = data["EvalCriteriaVersion"]
    return out
