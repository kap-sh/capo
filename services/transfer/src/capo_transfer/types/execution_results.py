"""Generated from Smithy shape ``com.amazonaws.transfer#ExecutionResults``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.execution_step_results


class ExecutionResults(TypedDict, closed=True):
    steps: NotRequired[
        "capo_transfer.types.execution_step_results.ExecutionStepResults"
    ]
    """<p>Specifies the details for the steps that are in the specified workflow.</p>"""
    on_exception_steps: NotRequired[
        "capo_transfer.types.execution_step_results.ExecutionStepResults"
    ]
    """<p>Specifies the steps (actions) to take if errors are encountered during execution of the workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionResults:
    out: ExecutionResults = {}  # type: ignore[typeddict-item]
    if data.get("Steps") is not None:
        import capo_transfer.types.execution_step_results

        out["steps"] = (
            capo_transfer.types.execution_step_results._deserialize_aws_json_1_1(
                data["Steps"]
            )
        )
    if data.get("OnExceptionSteps") is not None:
        import capo_transfer.types.execution_step_results

        out["on_exception_steps"] = (
            capo_transfer.types.execution_step_results._deserialize_aws_json_1_1(
                data["OnExceptionSteps"]
            )
        )
    return out
