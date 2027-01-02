"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_filter

TopicFilters: TypeAlias = list["capo_quicksight.types.topic_filter.TopicFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicFilters) -> list:
    import capo_quicksight.types.topic_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.topic_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TopicFilters:
    import capo_quicksight.types.topic_filter

    out: TopicFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.topic_filter._deserialize_json(item))
    return out


def _redact_sensitive(value: TopicFilters) -> list[Any]:
    import capo_quicksight.types.topic_filter

    return [
        capo_quicksight.types.topic_filter._redact_sensitive(item) for item in value
    ]
