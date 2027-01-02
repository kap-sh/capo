"""Generated from Smithy shape ``com.amazonaws.finspace#DbPaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.db_path

DbPaths: TypeAlias = list["capo_finspace.types.db_path.DbPath"]


# --- restJson1 ser/de ---
def _serialize_json(value: DbPaths) -> list:
    return list(value)


def _deserialize_json(data: list) -> DbPaths:
    return [item for item in data if item is not None]
