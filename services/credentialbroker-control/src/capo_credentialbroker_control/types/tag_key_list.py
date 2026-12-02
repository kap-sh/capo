"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.tag_key

TagKeyList: TypeAlias = list["capo_credentialbroker_control.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def serialize_json(value: TagKeyList) -> list:
    return list(value)


def deserialize_json(data: list) -> TagKeyList:
    return [item for item in data if item is not None]
