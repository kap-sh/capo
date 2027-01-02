"""Generated from Smithy shape ``com.amazonaws.qbusiness#FailedDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.failed_document

FailedDocuments: TypeAlias = list["capo_qbusiness.types.failed_document.FailedDocument"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedDocuments:
    import capo_qbusiness.types.failed_document

    out: FailedDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.failed_document._deserialize_json(item))
    return out
