"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document_details

DocumentDetailList: TypeAlias = list[
    "capo_qbusiness.types.document_details.DocumentDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentDetailList:
    import capo_qbusiness.types.document_details

    out: DocumentDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.document_details._deserialize_json(item))
    return out
