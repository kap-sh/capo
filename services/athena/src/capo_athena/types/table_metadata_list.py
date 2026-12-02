"""Generated from Smithy shape ``com.amazonaws.athena#TableMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.table_metadata

TableMetadataList: TypeAlias = list["capo_athena.types.table_metadata.TableMetadata"]


# --- restJson1 ser/de ---
def serialize_json(value: TableMetadataList) -> list:
    import capo_athena.types.table_metadata

    out: list = []
    for item in value:
        out.append(capo_athena.types.table_metadata.serialize_json(item))
    return out


def deserialize_json(data: list) -> TableMetadataList:
    import capo_athena.types.table_metadata

    out: TableMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.table_metadata.deserialize_json(item))
    return out
