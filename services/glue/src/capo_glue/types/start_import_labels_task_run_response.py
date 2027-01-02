"""Generated from Smithy shape ``com.amazonaws.glue#StartImportLabelsTaskRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class StartImportLabelsTaskRunResponse(TypedDict, closed=True):
    task_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique identifier for the task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartImportLabelsTaskRunResponse:
    out: StartImportLabelsTaskRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskRunId") is not None:
        out["task_run_id"] = data["TaskRunId"]
    return out
