"""Generated from Smithy shape ``com.amazonaws.customerprofiles#KeyMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.object_type_key_list

KeyMap: TypeAlias = dict[
    "capo_customer_profiles.types.name.name",
    "capo_customer_profiles.types.object_type_key_list.ObjectTypeKeyList",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: KeyMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_customer_profiles.types.object_type_key_list

        out[key] = capo_customer_profiles.types.object_type_key_list._serialize_json(
            value
        )
    return out


def _deserialize_json(data: dict) -> KeyMap:
    out: KeyMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_customer_profiles.types.object_type_key_list

        out[key] = capo_customer_profiles.types.object_type_key_list._deserialize_json(
            value
        )
    return out
