"""Generated from Smithy shape ``com.amazonaws.elementalinference#FeedReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.feed_id

FeedReferences: TypeAlias = list["capo_elementalinference.types.feed_id.FeedId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FeedReferences:
    return [item for item in data if item is not None]
