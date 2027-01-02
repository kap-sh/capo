"""Generated from Smithy shape ``com.amazonaws.cleanrooms#QueryTables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.table_alias

QueryTables: TypeAlias = list["capo_cleanrooms.types.table_alias.TableAlias"]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryTables) -> list:
    return list(value)


def _deserialize_json(data: list) -> QueryTables:
    return [item for item in data if item is not None]
