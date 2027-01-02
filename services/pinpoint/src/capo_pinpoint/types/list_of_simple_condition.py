"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfSimpleCondition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.simple_condition

ListOfSimpleCondition: TypeAlias = list[
    "capo_pinpoint.types.simple_condition.SimpleCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfSimpleCondition) -> list:
    import capo_pinpoint.types.simple_condition

    out: list = []
    for item in value:
        out.append(capo_pinpoint.types.simple_condition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfSimpleCondition:
    import capo_pinpoint.types.simple_condition

    out: ListOfSimpleCondition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.simple_condition._deserialize_json(item))
    return out
