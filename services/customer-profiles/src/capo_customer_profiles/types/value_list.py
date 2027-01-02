"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to255

ValueList: TypeAlias = list["capo_customer_profiles.types.string1_to255.string1To255"]


# --- restJson1 ser/de ---
def _serialize_json(value: ValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ValueList:
    return [item for item in data if item is not None]
