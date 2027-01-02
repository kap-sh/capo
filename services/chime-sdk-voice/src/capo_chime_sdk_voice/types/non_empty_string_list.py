"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#NonEmptyStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.string

NonEmptyStringList: TypeAlias = list["capo_chime_sdk_voice.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: NonEmptyStringList) -> list:
    return list(value)
