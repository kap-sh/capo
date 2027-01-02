"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#Issues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.issue

Issues: TypeAlias = list["capo_elasticsearch_service.types.issue.Issue"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Issues:
    return [item for item in data if item is not None]
