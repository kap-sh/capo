"""Generated from Smithy shape ``com.amazonaws.qbusiness#CreateIndexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.index_arn
    import capo_qbusiness.types.index_id


class CreateIndexResponse(TypedDict, closed=True):
    index_id: NotRequired["capo_qbusiness.types.index_id.IndexId"]
    """<p>The identifier for the Amazon Q Business index.</p>"""
    index_arn: NotRequired["capo_qbusiness.types.index_arn.IndexArn"]
    """<p> The Amazon Resource Name (ARN) of an Amazon Q Business index.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIndexResponse:
    out: CreateIndexResponse = {}  # type: ignore[typeddict-item]
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    if data.get("indexArn") is not None:
        out["index_arn"] = data["indexArn"]
    return out
