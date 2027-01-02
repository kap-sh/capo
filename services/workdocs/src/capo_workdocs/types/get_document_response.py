"""Generated from Smithy shape ``com.amazonaws.workdocs#GetDocumentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.custom_metadata_map
    import capo_workdocs.types.document_metadata


class GetDocumentResponse(TypedDict, closed=True):
    metadata: NotRequired["capo_workdocs.types.document_metadata.DocumentMetadata"]
    """<p>The metadata details of the document.</p>"""
    custom_metadata: NotRequired[
        "capo_workdocs.types.custom_metadata_map.CustomMetadataMap"
    ]
    """<p>The custom metadata on the document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDocumentResponse:
    out: GetDocumentResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_workdocs.types.document_metadata

        out["metadata"] = capo_workdocs.types.document_metadata._deserialize_json(
            data["Metadata"]
        )
    if data.get("CustomMetadata") is not None:
        import capo_workdocs.types.custom_metadata_map

        out["custom_metadata"] = (
            capo_workdocs.types.custom_metadata_map._deserialize_json(
                data["CustomMetadata"]
            )
        )
    return out


def _redact_sensitive(value: GetDocumentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_workdocs.types.document_metadata

        out["metadata"] = capo_workdocs.types.document_metadata._redact_sensitive(
            value["metadata"]
        )
    return out
