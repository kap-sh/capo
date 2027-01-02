"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#CitationLocation``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import DeserializationError, SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.document_char_location
    import capo_bedrock_runtime.types.document_chunk_location
    import capo_bedrock_runtime.types.document_page_location
    import capo_bedrock_runtime.types.search_result_location
    import capo_bedrock_runtime.types.web_location


class CitationLocationWebMember(TypedDict, closed=True):
    web: "capo_bedrock_runtime.types.web_location.WebLocation"


class CitationLocationDocumentCharMember(TypedDict, closed=True):
    documentChar: (
        "capo_bedrock_runtime.types.document_char_location.DocumentCharLocation"
    )


class CitationLocationDocumentPageMember(TypedDict, closed=True):
    documentPage: (
        "capo_bedrock_runtime.types.document_page_location.DocumentPageLocation"
    )


class CitationLocationDocumentChunkMember(TypedDict, closed=True):
    documentChunk: (
        "capo_bedrock_runtime.types.document_chunk_location.DocumentChunkLocation"
    )


class CitationLocationSearchResultLocationMember(TypedDict, closed=True):
    searchResultLocation: (
        "capo_bedrock_runtime.types.search_result_location.SearchResultLocation"
    )


CitationLocation: TypeAlias = (
    CitationLocationWebMember
    | CitationLocationDocumentCharMember
    | CitationLocationDocumentPageMember
    | CitationLocationDocumentChunkMember
    | CitationLocationSearchResultLocationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CitationLocation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CitationLocation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "web" in value:
        import capo_bedrock_runtime.types.web_location

        return {
            "web": capo_bedrock_runtime.types.web_location._serialize_json(value["web"])
        }
    elif "documentChar" in value:
        import capo_bedrock_runtime.types.document_char_location

        return {
            "documentChar": capo_bedrock_runtime.types.document_char_location._serialize_json(
                value["documentChar"]
            )
        }
    elif "documentPage" in value:
        import capo_bedrock_runtime.types.document_page_location

        return {
            "documentPage": capo_bedrock_runtime.types.document_page_location._serialize_json(
                value["documentPage"]
            )
        }
    elif "documentChunk" in value:
        import capo_bedrock_runtime.types.document_chunk_location

        return {
            "documentChunk": capo_bedrock_runtime.types.document_chunk_location._serialize_json(
                value["documentChunk"]
            )
        }
    elif "searchResultLocation" in value:
        import capo_bedrock_runtime.types.search_result_location

        return {
            "searchResultLocation": capo_bedrock_runtime.types.search_result_location._serialize_json(
                value["searchResultLocation"]
            )
        }
    else:
        raise SerializationError("CitationLocation: no variant present")


def _deserialize_json(data: dict) -> CitationLocation:
    if data.get("web") is not None:
        import capo_bedrock_runtime.types.web_location

        return {
            "web": capo_bedrock_runtime.types.web_location._deserialize_json(
                data["web"]
            )
        }
    elif data.get("documentChar") is not None:
        import capo_bedrock_runtime.types.document_char_location

        return {
            "documentChar": capo_bedrock_runtime.types.document_char_location._deserialize_json(
                data["documentChar"]
            )
        }
    elif data.get("documentPage") is not None:
        import capo_bedrock_runtime.types.document_page_location

        return {
            "documentPage": capo_bedrock_runtime.types.document_page_location._deserialize_json(
                data["documentPage"]
            )
        }
    elif data.get("documentChunk") is not None:
        import capo_bedrock_runtime.types.document_chunk_location

        return {
            "documentChunk": capo_bedrock_runtime.types.document_chunk_location._deserialize_json(
                data["documentChunk"]
            )
        }
    elif data.get("searchResultLocation") is not None:
        import capo_bedrock_runtime.types.search_result_location

        return {
            "searchResultLocation": capo_bedrock_runtime.types.search_result_location._deserialize_json(
                data["searchResultLocation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CitationLocation: no recognized variant key")
