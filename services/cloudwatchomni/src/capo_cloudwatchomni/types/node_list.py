"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#NodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.node

NodeList: TypeAlias = list["capo_cloudwatchomni.types.node.Node"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> NodeList:
    import capo_cloudwatchomni.types.node

    out: NodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.node._deserialize_cbor(item))
    return out
