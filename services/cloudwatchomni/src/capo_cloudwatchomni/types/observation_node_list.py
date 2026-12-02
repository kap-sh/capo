"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.observation_node

ObservationNodeList: TypeAlias = list[
    "capo_cloudwatchomni.types.observation_node.ObservationNode"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationNodeList) -> list:
    import capo_cloudwatchomni.types.observation_node

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.observation_node.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ObservationNodeList:
    import capo_cloudwatchomni.types.observation_node

    out: ObservationNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.observation_node.deserialize_cbor(item))
    return out
