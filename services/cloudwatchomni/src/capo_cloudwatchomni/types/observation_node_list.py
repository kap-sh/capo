"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_node

ObservationNodeList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_node.ObservationNode"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ObservationNodeList:
    import capo_cloudwatchomni.types.observation_node

    out: ObservationNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.observation_node._deserialize_cbor(item))
    return out
