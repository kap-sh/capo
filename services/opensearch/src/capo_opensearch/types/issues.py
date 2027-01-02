"""Generated from Smithy shape ``com.amazonaws.opensearch#Issues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.issue

Issues: TypeAlias = list["capo_opensearch.types.issue.Issue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Issues:
    return [item for item in data if item is not None]
