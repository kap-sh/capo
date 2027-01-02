"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ColumnNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.text

ColumnNamesList: TypeAlias = list["capo_customer_profiles.types.text.text"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnNamesList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ColumnNamesList:
    return [item for item in data if item is not None]
