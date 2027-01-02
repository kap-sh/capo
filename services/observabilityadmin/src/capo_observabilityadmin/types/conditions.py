"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Conditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.condition

Conditions: TypeAlias = list["capo_observabilityadmin.types.condition.Condition"]


# --- restJson1 ser/de ---
def _serialize_json(value: Conditions) -> list:
    import capo_observabilityadmin.types.condition

    out: list = []
    for item in value:
        out.append(capo_observabilityadmin.types.condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Conditions:
    import capo_observabilityadmin.types.condition

    out: Conditions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_observabilityadmin.types.condition._deserialize_json(item))
    return out
