"""Generated from Smithy shape ``com.amazonaws.customerprofiles#KeyValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.key_value_member

KeyValues: TypeAlias = list[
    "capo_customer_profiles.types.key_value_member.KeyValueMember"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyValues) -> list:
    return list(value)
