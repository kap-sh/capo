"""Generated from Smithy shape ``com.amazonaws.appmonetization#GroupByFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.identifier_field

GroupByFieldList: TypeAlias = list[
    "capo_appmonetization.types.identifier_field.IdentifierField"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupByFieldList) -> list:
    return list(value)


def _deserialize_json(data: list) -> GroupByFieldList:
    return [item for item in data if item is not None]
