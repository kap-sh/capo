"""Generated from Smithy shape ``com.amazonaws.memorydb#ReservedNodesOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.reserved_nodes_offering

ReservedNodesOfferingList: TypeAlias = list[
    "capo_memorydb.types.reserved_nodes_offering.ReservedNodesOffering"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReservedNodesOfferingList:
    import capo_memorydb.types.reserved_nodes_offering

    out: ReservedNodesOfferingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.reserved_nodes_offering._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ReservedNodesOfferingList:
    import capo_memorydb.types.reserved_nodes_offering

    out: ReservedNodesOfferingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.reserved_nodes_offering._deserialize_cbor(item))
    return out
