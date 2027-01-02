"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#TagsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.tag_key
    import capo_iot_managed_integrations.types.tag_value

TagsMap: TypeAlias = dict[
    "capo_iot_managed_integrations.types.tag_key.TagKey",
    "capo_iot_managed_integrations.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TagsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> TagsMap:
    out: TagsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
