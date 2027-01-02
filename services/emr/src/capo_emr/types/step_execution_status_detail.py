"""Generated from Smithy shape ``com.amazonaws.emr#StepExecutionStatusDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date
    import capo_emr.types.step_execution_state
    import capo_emr.types.xml_string


class StepExecutionStatusDetail(TypedDict, closed=True):
    state: NotRequired["capo_emr.types.step_execution_state.StepExecutionState"]
    """<p>The state of the step.</p>"""
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The creation date and time of the step.</p>"""
    start_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The start date and time of the step.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The completion date and time of the step.</p>"""
    last_state_change_reason: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>A description of the step's current state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepExecutionStatusDetail:
    out: StepExecutionStatusDetail = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_emr.types.step_execution_state

        out["state"] = capo_emr.types.step_execution_state._deserialize_aws_json_1_1(
            data["State"]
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
    if data.get("EndDateTime") is not None:
        import capo_emr.types.date

        out["end_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["EndDateTime"]
        )
    if data.get("LastStateChangeReason") is not None:
        out["last_state_change_reason"] = data["LastStateChangeReason"]
    return out
