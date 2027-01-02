"""Generated from Smithy shape ``com.amazonaws.qbusiness#ContentSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qbusiness.errors import SerializationError
from capo_qbusiness.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qbusiness.types.retriever_content_source


class ContentSourceRetrieverMember(TypedDict, closed=True):
    retriever: "capo_qbusiness.types.retriever_content_source.RetrieverContentSource"


ContentSource: TypeAlias = ContentSourceRetrieverMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ContentSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "retriever" in value:
        import capo_qbusiness.types.retriever_content_source

        return {
            "retriever": capo_qbusiness.types.retriever_content_source._serialize_json(
                value["retriever"]
            )
        }
    else:
        raise SerializationError("ContentSource: no variant present")
