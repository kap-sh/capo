"""Generated from Smithy shape ``com.amazonaws.glue#StartMLLabelingSetGenerationTaskRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class StartMLLabelingSetGenerationTaskRunResponse(TypedDict, closed=True):
    task_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run identifier that is associated with this task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> StartMLLabelingSetGenerationTaskRunResponse:
    out: StartMLLabelingSetGenerationTaskRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("TaskRunId") is not None:
        out["task_run_id"] = data["TaskRunId"]
    return out
