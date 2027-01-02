"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentCaseResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_evaluator_result_list
    import capo_cloudwatchomni.types.case_execution_status
    import capo_cloudwatchomni.types.case_id
    import capo_cloudwatchomni.types.case_status_reason
    import capo_cloudwatchomni.types.case_turn_list


class ExperimentCaseResult(TypedDict, closed=True):
    case_id: "capo_cloudwatchomni.types.case_id.CaseId"
    """The ID of the dataset case. Each case can appear at most once in a request."""
    session_id: NotRequired["str"]
    """The ID of the session in which the target ran the case."""
    execution_status: (
        "capo_cloudwatchomni.types.case_execution_status.CaseExecutionStatus"
    )
    """The outcome of running the case against the target, before scoring."""
    status_reason: NotRequired[
        "capo_cloudwatchomni.types.case_status_reason.CaseStatusReason"
    ]
    """The reason for the execution status. Required when executionStatus is TARGET_ERROR or TIMED_OUT, optional for NOT_RUN, and absent for COMPLETED."""
    turns: NotRequired["capo_cloudwatchomni.types.case_turn_list.CaseTurnList"]
    """The turns of the case, up to 50, in the order they ran."""
    evaluators: NotRequired[
        "capo_cloudwatchomni.types.case_evaluator_result_list.CaseEvaluatorResultList"
    ]
    """The evaluator results for the case, up to 20. Each entry refers to one of the run's evaluators."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentCaseResult) -> dict:
    out: dict = {}
    out["caseId"] = value["case_id"]
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    import capo_cloudwatchomni.types.case_execution_status

    out["executionStatus"] = (
        capo_cloudwatchomni.types.case_execution_status._serialize_cbor(
            value["execution_status"]
        )
    )
    if "status_reason" in value:
        import capo_cloudwatchomni.types.case_status_reason

        out["statusReason"] = (
            capo_cloudwatchomni.types.case_status_reason._serialize_cbor(
                value["status_reason"]
            )
        )
    if "turns" in value:
        import capo_cloudwatchomni.types.case_turn_list

        out["turns"] = capo_cloudwatchomni.types.case_turn_list._serialize_cbor(
            value["turns"]
        )
    if "evaluators" in value:
        import capo_cloudwatchomni.types.case_evaluator_result_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.case_evaluator_result_list._serialize_cbor(
                value["evaluators"]
            )
        )
    return out


def _redact_sensitive(value: ExperimentCaseResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "turns" in value:
        import capo_cloudwatchomni.types.case_turn_list

        out["turns"] = capo_cloudwatchomni.types.case_turn_list._redact_sensitive(
            value["turns"]
        )
    if "evaluators" in value:
        import capo_cloudwatchomni.types.case_evaluator_result_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.case_evaluator_result_list._redact_sensitive(
                value["evaluators"]
            )
        )
    return out
