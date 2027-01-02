"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicSearchFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_search_filter

TopicSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.topic_search_filter.TopicSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicSearchFilterList) -> list:
    import capo_quicksight.types.topic_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.topic_search_filter._serialize_json(item))
    return out


def _redact_sensitive(value: TopicSearchFilterList) -> list[Any]:
    import capo_quicksight.types.topic_search_filter

    return [
        capo_quicksight.types.topic_search_filter._redact_sensitive(item)
        for item in value
    ]
