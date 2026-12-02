"""Generated from Smithy shape ``com.amazonaws.athena#NotebookMetadataArray``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.notebook_metadata

NotebookMetadataArray: TypeAlias = list[
    "capo_athena.types.notebook_metadata.NotebookMetadata"
]


# --- restJson1 ser/de ---
def serialize_json(value: NotebookMetadataArray) -> list:
    import capo_athena.types.notebook_metadata

    out: list = []
    for item in value:
        out.append(capo_athena.types.notebook_metadata.serialize_json(item))
    return out


def deserialize_json(data: list) -> NotebookMetadataArray:
    import capo_athena.types.notebook_metadata

    out: NotebookMetadataArray = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.notebook_metadata.deserialize_json(item))
    return out
