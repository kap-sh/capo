"""Generated from Smithy shape ``com.amazonaws.lakeformation#TagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tag_value

TagValueList: TypeAlias = list["capo_lakeformation.types.lf_tag_value.LFTagValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TagValueList:
    return [item for item in data if item is not None]
