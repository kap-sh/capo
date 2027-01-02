"""Generated from Smithy shape ``com.amazonaws.ssm#GetExecutionPreviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.execution_preview_id


class GetExecutionPreviewRequest(TypedDict, closed=True):
    execution_preview_id: "capo_ssm.types.execution_preview_id.ExecutionPreviewId"
    """<p>The ID of the existing execution preview.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetExecutionPreviewRequest) -> dict:
    out: dict = {}
    out["ExecutionPreviewId"] = value["execution_preview_id"]
    return out
