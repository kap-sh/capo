"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExecutionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.date
    import capo_config_service.types.remediation_execution_state
    import capo_config_service.types.remediation_execution_steps
    import capo_config_service.types.resource_key


class RemediationExecutionStatus(TypedDict, closed=True):
    resource_key: NotRequired["capo_config_service.types.resource_key.ResourceKey"]
    state: NotRequired[
        "capo_config_service.types.remediation_execution_state.RemediationExecutionState"
    ]
    """<p>ENUM of the values.</p>"""
    step_details: NotRequired[
        "capo_config_service.types.remediation_execution_steps.RemediationExecutionSteps"
    ]
    """<p>Details of every step.</p>"""
    invocation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>Start time when the remediation was executed.</p>"""
    last_updated_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time when the remediation execution was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemediationExecutionStatus:
    out: RemediationExecutionStatus = {}  # type: ignore[typeddict-item]
    if data.get("ResourceKey") is not None:
        import capo_config_service.types.resource_key

        out["resource_key"] = (
            capo_config_service.types.resource_key._deserialize_aws_json_1_1(
                data["ResourceKey"]
            )
        )
    if data.get("State") is not None:
        import capo_config_service.types.remediation_execution_state

        out["state"] = (
            capo_config_service.types.remediation_execution_state._deserialize_aws_json_1_1(
                data["State"]
            )
        )
    if data.get("StepDetails") is not None:
        import capo_config_service.types.remediation_execution_steps

        out["step_details"] = (
            capo_config_service.types.remediation_execution_steps._deserialize_aws_json_1_1(
                data["StepDetails"]
            )
        )
    if data.get("InvocationTime") is not None:
        import capo_config_service.types.date

        out["invocation_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["InvocationTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_config_service.types.date

        out["last_updated_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    return out
