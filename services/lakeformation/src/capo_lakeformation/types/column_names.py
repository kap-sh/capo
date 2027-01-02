"""Generated from Smithy shape ``com.amazonaws.lakeformation#ColumnNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.name_string

ColumnNames: TypeAlias = list["capo_lakeformation.types.name_string.NameString"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnNames) -> list:
    return list(value)


def _deserialize_json(data: list) -> ColumnNames:
    return [item for item in data if item is not None]
