"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExecutionStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.date
    import capo_config_service.types.remediation_execution_step_state
    import capo_config_service.types.string


class RemediationExecutionStep(TypedDict, closed=True):
    name: NotRequired["capo_config_service.types.string.String"]
    """<p>The details of the step.</p>"""
    state: NotRequired[
        "capo_config_service.types.remediation_execution_step_state.RemediationExecutionStepState"
    ]
    """<p>The valid status of the step.</p>"""
    error_message: NotRequired["capo_config_service.types.string.String"]
    """<p>An error message if the step was interrupted during execution.</p>"""
    start_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time when the step started.</p>"""
    stop_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time when the step stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemediationExecutionStep:
    out: RemediationExecutionStep = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("State") is not None:
        import capo_config_service.types.remediation_execution_step_state

        out["state"] = (
            capo_config_service.types.remediation_execution_step_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("StartTime") is not None:
        import capo_config_service.types.date

        out["start_time"] = capo_config_service.types.date._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("StopTime") is not None:
        import capo_config_service.types.date

        out["stop_time"] = capo_config_service.types.date._deserialize_aws_json_1_1(
            data["StopTime"]
        )
    return out
