"""Generated from Smithy shape ``com.amazonaws.quicksight#ListKnowledgeBaseRefreshSchedulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_id
    import capo_quicksight.types.max_results
    import capo_quicksight.types.next_token


class ListKnowledgeBaseRefreshSchedulesRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    knowledge_base_id: "capo_quicksight.types.knowledge_base_id.KnowledgeBaseId"
    """<p>The unique identifier for the knowledge base.</p>"""
    next_token: NotRequired["capo_quicksight.types.next_token.NextToken"]
    """<p>The token for the next set of results. If you don't specify a value, the request returns the first page of results.</p>"""
    max_results: NotRequired["capo_quicksight.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single page. Valid values are 1 through 100. If you don't specify a value, the default is 25.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListKnowledgeBaseRefreshSchedulesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListKnowledgeBaseRefreshSchedulesRequest:
    out: ListKnowledgeBaseRefreshSchedulesRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("KnowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["KnowledgeBaseId"]
    else:
        out["knowledge_base_id"] = ""
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
