"""Generated from Smithy shape ``com.amazonaws.ssm#GetAutomationExecutionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.automation_execution


class GetAutomationExecutionResult(TypedDict, closed=True):
    automation_execution: NotRequired[
        "capo_ssm.types.automation_execution.AutomationExecution"
    ]
    """<p>Detailed information about the current state of an automation execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAutomationExecutionResult:
    out: GetAutomationExecutionResult = {}  # type: ignore[typeddict-item]
    if data.get("AutomationExecution") is not None:
        import capo_ssm.types.automation_execution

        out["automation_execution"] = (
            capo_ssm.types.automation_execution._deserialize_aws_json_1_1(
                data["AutomationExecution"]
            )
        )
    return out
