"""Generated from Smithy shape ``com.amazonaws.workdocs#DocumentVersionMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.document_version_metadata

DocumentVersionMetadataList: TypeAlias = list[
    "capo_workdocs.types.document_version_metadata.DocumentVersionMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentVersionMetadataList:
    import capo_workdocs.types.document_version_metadata

    out: DocumentVersionMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workdocs.types.document_version_metadata._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: DocumentVersionMetadataList) -> list[Any]:
    import capo_workdocs.types.document_version_metadata

    return [
        capo_workdocs.types.document_version_metadata._redact_sensitive(item)
        for item in value
    ]
