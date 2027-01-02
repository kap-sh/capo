"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.tag_value

TagValueList: TypeAlias = list["capo_resiliencehubv2.types.tag_value.TagValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TagValueList:
    return [item for item in data if item is not None]
