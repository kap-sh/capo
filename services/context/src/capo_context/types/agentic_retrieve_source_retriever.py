"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveSourceRetriever``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.source_retriever_id


class AgenticRetrieveSourceRetriever(TypedDict, closed=True):
    identifier: "capo_context.types.source_retriever_id.SourceRetrieverId"
    """<p>The source's identifier: an agent context ARN, a knowledge base ID, or a data source ARN.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveSourceRetriever) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out


def deserialize_cbor(data: dict) -> AgenticRetrieveSourceRetriever:
    out: AgenticRetrieveSourceRetriever = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
