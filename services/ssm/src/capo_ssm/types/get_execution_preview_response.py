"""Generated from Smithy shape ``com.amazonaws.ssm#GetExecutionPreviewResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.date_time
    import capo_ssm.types.execution_preview
    import capo_ssm.types.execution_preview_id
    import capo_ssm.types.execution_preview_status
    import capo_ssm.types.string


class GetExecutionPreviewResponse(TypedDict, closed=True):
    execution_preview_id: NotRequired[
        "capo_ssm.types.execution_preview_id.ExecutionPreviewId"
    ]
    """<p>The generated ID for the existing execution preview.</p>"""
    ended_at: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>A UTC timestamp indicating when the execution preview operation ended.</p>"""
    status: NotRequired[
        "capo_ssm.types.execution_preview_status.ExecutionPreviewStatus"
    ]
    """<p>The current status of the execution preview operation.</p>"""
    status_message: NotRequired["capo_ssm.types.string.String"]
    """<p>Supplemental information about the current status of the execution preview.</p>"""
    execution_preview: NotRequired["capo_ssm.types.execution_preview.ExecutionPreview"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetExecutionPreviewResponse:
    out: GetExecutionPreviewResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionPreviewId") is not None:
        out["execution_preview_id"] = data["ExecutionPreviewId"]
    if data.get("EndedAt") is not None:
        import capo_ssm.types.date_time

        out["ended_at"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["EndedAt"]
        )
    if data.get("Status") is not None:
        import capo_ssm.types.execution_preview_status

        out["status"] = (
            capo_ssm.types.execution_preview_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ExecutionPreview") is not None:
        import capo_ssm.types.execution_preview

        out["execution_preview"] = (
            capo_ssm.types.execution_preview._deserialize_aws_json_1_1(
                data["ExecutionPreview"]
            )
        )
    return out
