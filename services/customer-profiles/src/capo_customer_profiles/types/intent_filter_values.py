"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to255

IntentFilterValues: TypeAlias = list[
    "capo_customer_profiles.types.string1_to255.string1To255"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntentFilterValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> IntentFilterValues:
    return [item for item in data if item is not None]
