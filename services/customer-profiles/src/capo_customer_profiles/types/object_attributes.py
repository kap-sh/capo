"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ObjectAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.object_attribute

ObjectAttributes: TypeAlias = list[
    "capo_customer_profiles.types.object_attribute.ObjectAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectAttributes) -> list:
    import capo_customer_profiles.types.object_attribute

    out: list = []
    for item in value:
        out.append(capo_customer_profiles.types.object_attribute._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ObjectAttributes:
    import capo_customer_profiles.types.object_attribute

    out: ObjectAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.object_attribute._deserialize_json(item)
        )
    return out
