"""Generated from Smithy shape ``com.amazonaws.ssmincidents#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.tag_key

TagKeyList: TypeAlias = list["capo_ssm_incidents.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
