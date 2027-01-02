"""Generated from Smithy shape ``com.amazonaws.quicksight#UploadedDocumentMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.uploaded_document_name


class UploadedDocumentMetadata(TypedDict, closed=True):
    name: NotRequired[
        "capo_quicksight.types.uploaded_document_name.UploadedDocumentName"
    ]
    """<p>The name of the uploaded document.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UploadedDocumentMetadata) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> UploadedDocumentMetadata:
    out: UploadedDocumentMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
