"""Generated from Smithy shape ``com.amazonaws.qconnect#OrConditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.or_condition

OrConditions: TypeAlias = list["capo_qconnect.types.or_condition.OrCondition"]


# --- restJson1 ser/de ---
def _serialize_json(value: OrConditions) -> list:
    import capo_qconnect.types.or_condition

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.or_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OrConditions:
    import capo_qconnect.types.or_condition

    out: OrConditions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.or_condition._deserialize_json(item))
    return out
