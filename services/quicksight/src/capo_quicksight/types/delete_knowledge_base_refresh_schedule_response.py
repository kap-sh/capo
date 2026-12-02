"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteKnowledgeBaseRefreshScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_arn
    import capo_quicksight.types.schedule_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DeleteKnowledgeBaseRefreshScheduleResponse(TypedDict, closed=True):
    schedule_id: "capo_quicksight.types.schedule_id.ScheduleId"
    """<p>The unique identifier for the deleted refresh schedule.</p>"""
    knowledge_base_arn: "capo_quicksight.types.knowledge_base_arn.KnowledgeBaseArn"
    """<p>The Amazon Resource Name (ARN) of the knowledge base that the schedule applied to.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: NotRequired["capo_quicksight.types.status_code.StatusCode"]
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteKnowledgeBaseRefreshScheduleResponse) -> dict:
    out: dict = {}
    out["ScheduleId"] = value["schedule_id"]
    out["KnowledgeBaseArn"] = value["knowledge_base_arn"]
    if "request_id" in value:
        out["RequestId"] = value["request_id"]
    return out


def deserialize_json(data: dict) -> DeleteKnowledgeBaseRefreshScheduleResponse:
    out: DeleteKnowledgeBaseRefreshScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScheduleId") is not None:
        out["schedule_id"] = data["ScheduleId"]
    else:
        out["schedule_id"] = ""
    if data.get("KnowledgeBaseArn") is not None:
        out["knowledge_base_arn"] = data["KnowledgeBaseArn"]
    else:
        out["knowledge_base_arn"] = ""
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
