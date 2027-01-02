"""Generated from Smithy shape ``com.amazonaws.opensearch#NodeOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.node_option

NodeOptionsList: TypeAlias = list["capo_opensearch.types.node_option.NodeOption"]


# --- restJson1 ser/de ---
def _serialize_json(value: NodeOptionsList) -> list:
    import capo_opensearch.types.node_option

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.node_option._serialize_json(item))
    return out


def _deserialize_json(data: list) -> NodeOptionsList:
    import capo_opensearch.types.node_option

    out: NodeOptionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.node_option._deserialize_json(item))
    return out
