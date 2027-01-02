"""Generated from Smithy shape ``com.amazonaws.memorydb#NodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.node

NodeList: TypeAlias = list["capo_memorydb.types.node.Node"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NodeList:
    import capo_memorydb.types.node

    out: NodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.node._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> NodeList:
    import capo_memorydb.types.node

    out: NodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.node._deserialize_cbor(item))
    return out
