"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteKnowledgeBaseRefreshScheduleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_id
    import capo_quicksight.types.schedule_id


class DeleteKnowledgeBaseRefreshScheduleRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_id: "capo_quicksight.types.knowledge_base_id.KnowledgeBaseId"
    """<p>The unique identifier for the knowledge base.</p>"""
    schedule_id: "capo_quicksight.types.schedule_id.ScheduleId"
    """<p>The unique identifier for the refresh schedule to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteKnowledgeBaseRefreshScheduleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteKnowledgeBaseRefreshScheduleRequest:
    out: DeleteKnowledgeBaseRefreshScheduleRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("KnowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["KnowledgeBaseId"]
    else:
        out["knowledge_base_id"] = ""
    if data.get("ScheduleId") is not None:
        out["schedule_id"] = data["ScheduleId"]
    else:
        out["schedule_id"] = ""
    return out
