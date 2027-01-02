"""Generated from Smithy shape ``com.amazonaws.qbusiness#CreateRetrieverResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.retriever_arn
    import capo_qbusiness.types.retriever_id


class CreateRetrieverResponse(TypedDict, closed=True):
    retriever_id: NotRequired["capo_qbusiness.types.retriever_id.RetrieverId"]
    """<p>The identifier of the retriever you are using.</p>"""
    retriever_arn: NotRequired["capo_qbusiness.types.retriever_arn.RetrieverArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role associated with a retriever.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRetrieverResponse:
    out: CreateRetrieverResponse = {}  # type: ignore[typeddict-item]
    if data.get("retrieverId") is not None:
        out["retriever_id"] = data["retrieverId"]
    if data.get("retrieverArn") is not None:
        out["retriever_arn"] = data["retrieverArn"]
    return out
