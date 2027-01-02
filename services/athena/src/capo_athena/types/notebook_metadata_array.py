"""Generated from Smithy shape ``com.amazonaws.athena#NotebookMetadataArray``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.notebook_metadata

NotebookMetadataArray: TypeAlias = list[
    "capo_athena.types.notebook_metadata.NotebookMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotebookMetadataArray:
    import capo_athena.types.notebook_metadata

    out: NotebookMetadataArray = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.notebook_metadata._deserialize_json(item))
    return out
