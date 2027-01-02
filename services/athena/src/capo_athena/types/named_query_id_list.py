"""Generated from Smithy shape ``com.amazonaws.athena#NamedQueryIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.named_query_id

NamedQueryIdList: TypeAlias = list["capo_athena.types.named_query_id.NamedQueryId"]


# --- restJson1 ser/de ---
def _serialize_json(value: NamedQueryIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NamedQueryIdList:
    return [item for item in data if item is not None]
