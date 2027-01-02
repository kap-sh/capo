"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.delete_document

DeleteDocuments: TypeAlias = list["capo_qbusiness.types.delete_document.DeleteDocument"]


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDocuments) -> list:
    import capo_qbusiness.types.delete_document

    out: list = []
    for item in value:
        out.append(capo_qbusiness.types.delete_document._serialize_json(item))
    return out
