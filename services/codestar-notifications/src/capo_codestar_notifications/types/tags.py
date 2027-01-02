"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_notifications.types.tag_key
    import capo_codestar_notifications.types.tag_value

Tags: TypeAlias = dict[
    "capo_codestar_notifications.types.tag_key.TagKey",
    "capo_codestar_notifications.types.tag_value.TagValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Tags) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> Tags:
    out: Tags = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
