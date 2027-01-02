"""Generated from Smithy shape ``com.amazonaws.workdocs#DocumentMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.document_metadata

DocumentMetadataList: TypeAlias = list[
    "capo_workdocs.types.document_metadata.DocumentMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentMetadataList:
    import capo_workdocs.types.document_metadata

    out: DocumentMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.document_metadata._deserialize_json(item))
    return out


def _redact_sensitive(value: DocumentMetadataList) -> list[Any]:
    import capo_workdocs.types.document_metadata

    return [
        capo_workdocs.types.document_metadata._redact_sensitive(item) for item in value
    ]
