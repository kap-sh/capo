"""Generated from Smithy shape ``com.amazonaws.swf#HistoryEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_swf.types.history_event

HistoryEventList: TypeAlias = list["capo_swf.types.history_event.HistoryEvent"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> HistoryEventList:
    import capo_swf.types.history_event

    out: HistoryEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_swf.types.history_event._deserialize_aws_json_1_0(item))
    return out
