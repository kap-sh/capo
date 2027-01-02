"""Generated from Smithy shape ``com.amazonaws.connect#Conditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.condition

Conditions: TypeAlias = list["capo_connect.types.condition.Condition"]


# --- restJson1 ser/de ---
def _serialize_json(value: Conditions) -> list:
    import capo_connect.types.condition

    out: list = []
    for item in value:
        out.append(capo_connect.types.condition._serialize_json(item))
    return out
