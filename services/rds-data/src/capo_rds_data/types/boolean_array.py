"""Generated from Smithy shape ``com.amazonaws.rdsdata#BooleanArray``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds_data.types.boxed_boolean

BooleanArray: TypeAlias = list["capo_rds_data.types.boxed_boolean.BoxedBoolean | None"]


# --- restJson1 ser/de ---
def _serialize_json(value: BooleanArray) -> list:
    return list(value)


def _deserialize_json(data: list) -> BooleanArray:
    return list(data)
