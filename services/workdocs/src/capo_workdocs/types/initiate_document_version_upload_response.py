"""Generated from Smithy shape ``com.amazonaws.workdocs#InitiateDocumentVersionUploadResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.document_metadata
    import capo_workdocs.types.upload_metadata


class InitiateDocumentVersionUploadResponse(TypedDict, closed=True):
    metadata: NotRequired["capo_workdocs.types.document_metadata.DocumentMetadata"]
    """<p>The document metadata.</p>"""
    upload_metadata: NotRequired["capo_workdocs.types.upload_metadata.UploadMetadata"]
    """<p>The upload metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InitiateDocumentVersionUploadResponse:
    out: InitiateDocumentVersionUploadResponse = {}  # type: ignore[typeddict-item]
    if data.get("Metadata") is not None:
        import capo_workdocs.types.document_metadata

        out["metadata"] = capo_workdocs.types.document_metadata._deserialize_json(
            data["Metadata"]
        )
    if data.get("UploadMetadata") is not None:
        import capo_workdocs.types.upload_metadata

        out["upload_metadata"] = capo_workdocs.types.upload_metadata._deserialize_json(
            data["UploadMetadata"]
        )
    return out


def _redact_sensitive(value: InitiateDocumentVersionUploadResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_workdocs.types.document_metadata

        out["metadata"] = capo_workdocs.types.document_metadata._redact_sensitive(
            value["metadata"]
        )
    if "upload_metadata" in value:
        import capo_workdocs.types.upload_metadata

        out["upload_metadata"] = capo_workdocs.types.upload_metadata._redact_sensitive(
            value["upload_metadata"]
        )
    return out
