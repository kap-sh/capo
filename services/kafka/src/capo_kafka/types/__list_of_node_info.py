"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfNodeInfo``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.node_info

__listOfNodeInfo: TypeAlias = list["capo_kafka.types.node_info.NodeInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfNodeInfo:
    import capo_kafka.types.node_info

    out: __listOfNodeInfo = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.node_info._deserialize_json(item))
    return out
