"""Generated from Smithy shape ``com.amazonaws.emr#JobFlowExecutionStatusDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date
    import capo_emr.types.job_flow_execution_state
    import capo_emr.types.xml_string


class JobFlowExecutionStatusDetail(TypedDict, closed=True):
    state: NotRequired["capo_emr.types.job_flow_execution_state.JobFlowExecutionState"]
    """<p>The state of the job flow.</p>"""
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The creation date and time of the job flow.</p>"""
    start_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The start date and time of the job flow.</p>"""
    ready_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the job flow was ready to start running bootstrap actions.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The completion date and time of the job flow.</p>"""
    last_state_change_reason: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>Description of the job flow last changed state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobFlowExecutionStatusDetail:
    out: JobFlowExecutionStatusDetail = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.job_flow_execution_state

        out["state"] = (
            capo_emr.types.job_flow_execution_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("CreationDateTime") is not None:
        import capo_emr.types.date

        out["creation_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationDateTime"]
        )
    if data.get("StartDateTime") is not None:
        import capo_emr.types.date

        out["start_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["StartDateTime"]
        )
    if data.get("ReadyDateTime") is not None:
        import capo_emr.types.date

        out["ready_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["ReadyDateTime"]
        )
    if data.get("EndDateTime") is not None:
        import capo_emr.types.date

        out["end_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["EndDateTime"]
        )
    if data.get("LastStateChangeReason") is not None:
        out["last_state_change_reason"] = data["LastStateChangeReason"]
    return out
