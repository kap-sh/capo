"""Generated from Smithy shape ``com.amazonaws.glue#StartWorkflowRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id_string


class StartWorkflowRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>An Id for the new run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartWorkflowRunResponse:
    out: StartWorkflowRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    return out
