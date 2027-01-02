"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EdgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.edge

EdgeList: TypeAlias = list["capo_cloudwatchomni.types.edge.Edge"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EdgeList:
    import capo_cloudwatchomni.types.edge

    out: EdgeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.edge._deserialize_cbor(item))
    return out
