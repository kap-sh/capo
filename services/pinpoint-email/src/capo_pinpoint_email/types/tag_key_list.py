"""Generated from Smithy shape ``com.amazonaws.pinpointemail#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.tag_key

TagKeyList: TypeAlias = list["capo_pinpoint_email.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
