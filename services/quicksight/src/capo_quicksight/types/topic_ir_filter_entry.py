"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicIRFilterEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.topic_ir_filter_option

TopicIRFilterEntry: TypeAlias = list[
    "capo_quicksight.types.topic_ir_filter_option.TopicIRFilterOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TopicIRFilterEntry) -> list:
    import capo_quicksight.types.topic_ir_filter_option

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.topic_ir_filter_option._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TopicIRFilterEntry:
    import capo_quicksight.types.topic_ir_filter_option

    out: TopicIRFilterEntry = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.topic_ir_filter_option._deserialize_json(item))
    return out
