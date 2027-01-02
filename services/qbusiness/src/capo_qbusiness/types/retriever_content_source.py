"""Generated from Smithy shape ``com.amazonaws.qbusiness#RetrieverContentSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.retriever_id


class RetrieverContentSource(TypedDict, closed=True):
    retriever_id: "capo_qbusiness.types.retriever_id.RetrieverId"
    """<p>The unique identifier of the retriever to use as the content source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RetrieverContentSource) -> dict:
    out: dict = {}
    out["retrieverId"] = value["retriever_id"]
    return out
