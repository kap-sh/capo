"""Generated from Smithy shape ``com.amazonaws.omics#PropagatedSetLevelTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.tag_key

PropagatedSetLevelTags: TypeAlias = list["capo_omics.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: PropagatedSetLevelTags) -> list:
    return list(value)


def _deserialize_json(data: list) -> PropagatedSetLevelTags:
    return [item for item in data if item is not None]
