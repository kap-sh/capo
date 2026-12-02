"""Generated from Smithy shape ``com.amazonaws.context#NeighborNodeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.neighbor_node

NeighborNodeList: TypeAlias = list["capo_context.types.neighbor_node.NeighborNode"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: NeighborNodeList) -> list:
    import capo_context.types.neighbor_node

    out: list = []
    for item in value:
        out.append(capo_context.types.neighbor_node.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> NeighborNodeList:
    import capo_context.types.neighbor_node

    out: NeighborNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.neighbor_node.deserialize_cbor(item))
    return out


def redact_sensitive(value: NeighborNodeList) -> list[Any]:
    import capo_context.types.neighbor_node

    return [capo_context.types.neighbor_node.redact_sensitive(item) for item in value]
