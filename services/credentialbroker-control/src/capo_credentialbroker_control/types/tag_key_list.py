"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.tag_key

TagKeyList: TypeAlias = list["capo_credentialbroker_control.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
