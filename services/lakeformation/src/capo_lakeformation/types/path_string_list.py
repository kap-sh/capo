"""Generated from Smithy shape ``com.amazonaws.lakeformation#PathStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.path_string

PathStringList: TypeAlias = list["capo_lakeformation.types.path_string.PathString"]


# --- restJson1 ser/de ---
def _serialize_json(value: PathStringList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PathStringList:
    return [item for item in data if item is not None]
