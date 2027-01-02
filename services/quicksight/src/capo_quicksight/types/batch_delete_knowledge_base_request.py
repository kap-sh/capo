"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeleteKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.batch_delete_knowledge_base_request_knowledge_base_ids_list
    import capo_quicksight.types.kb_aws_account_id


class BatchDeleteKnowledgeBaseRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_ids: "capo_quicksight.types.batch_delete_knowledge_base_request_knowledge_base_ids_list.BatchDeleteKnowledgeBaseRequestKnowledgeBaseIdsList"
    """<p>A list of knowledge base identifiers to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteKnowledgeBaseRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.batch_delete_knowledge_base_request_knowledge_base_ids_list

    out["KnowledgeBaseIds"] = (
        capo_quicksight.types.batch_delete_knowledge_base_request_knowledge_base_ids_list._serialize_json(
            value["knowledge_base_ids"]
        )
    )
    return out
