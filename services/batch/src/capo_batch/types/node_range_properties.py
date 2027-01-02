"""Generated from Smithy shape ``com.amazonaws.batch#NodeRangeProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.node_range_property

NodeRangeProperties: TypeAlias = list[
    "capo_batch.types.node_range_property.NodeRangeProperty"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NodeRangeProperties) -> list:
    import capo_batch.types.node_range_property

    out: list = []
    for item in value:
        out.append(capo_batch.types.node_range_property._serialize_json(item))
    return out


def _deserialize_json(data: list) -> NodeRangeProperties:
    import capo_batch.types.node_range_property

    out: NodeRangeProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.node_range_property._deserialize_json(item))
    return out
