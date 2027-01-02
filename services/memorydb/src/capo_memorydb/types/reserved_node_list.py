"""Generated from Smithy shape ``com.amazonaws.memorydb#ReservedNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.reserved_node

ReservedNodeList: TypeAlias = list["capo_memorydb.types.reserved_node.ReservedNode"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservedNodeList:
    import capo_memorydb.types.reserved_node

    out: ReservedNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.reserved_node._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReservedNodeList:
    import capo_memorydb.types.reserved_node

    out: ReservedNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.reserved_node._deserialize_cbor(item))
    return out
