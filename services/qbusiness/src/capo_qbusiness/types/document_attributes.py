"""Generated from Smithy shape ``com.amazonaws.qbusiness#DocumentAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.document_attribute

DocumentAttributes: TypeAlias = list[
    "capo_qbusiness.types.document_attribute.DocumentAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentAttributes) -> list:
    import capo_qbusiness.types.document_attribute

    out: list = []
    for item in value:
        out.append(capo_qbusiness.types.document_attribute._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DocumentAttributes:
    import capo_qbusiness.types.document_attribute

    out: DocumentAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.document_attribute._deserialize_json(item))
    return out
