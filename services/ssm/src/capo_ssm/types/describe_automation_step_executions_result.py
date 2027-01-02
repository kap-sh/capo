"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeAutomationStepExecutionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.next_token
    import capo_ssm.types.step_execution_list


class DescribeAutomationStepExecutionsResult(TypedDict, closed=True):
    step_executions: NotRequired["capo_ssm.types.step_execution_list.StepExecutionList"]
    """<p>A list of details about the current state of all steps that make up an execution.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAutomationStepExecutionsResult:
    out: DescribeAutomationStepExecutionsResult = {}  # type: ignore[typeddict-item]
    if data.get("StepExecutions") is not None:
        import capo_ssm.types.step_execution_list

        out["step_executions"] = (
            capo_ssm.types.step_execution_list._deserialize_aws_json_1_1(
                data["StepExecutions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
