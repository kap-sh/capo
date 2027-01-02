"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.tag_key

TagKeyList: TypeAlias = list["capo_chime_sdk_media_pipelines.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
