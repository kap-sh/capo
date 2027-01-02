"""Generated from Smithy shape ``com.amazonaws.appflow#CancelFlowExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.execution_ids


class CancelFlowExecutionsResponse(TypedDict, closed=True):
    invalid_executions: NotRequired["capo_appflow.types.execution_ids.ExecutionIds"]
    """<p>The IDs of runs that Amazon AppFlow couldn't cancel. These runs might be ineligible for canceling because they haven't started yet or have already completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelFlowExecutionsResponse:
    out: CancelFlowExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("invalidExecutions") is not None:
        import capo_appflow.types.execution_ids

        out["invalid_executions"] = capo_appflow.types.execution_ids._deserialize_json(
            data["invalidExecutions"]
        )
    return out
