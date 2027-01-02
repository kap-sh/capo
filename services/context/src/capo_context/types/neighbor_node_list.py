"""Generated from Smithy shape ``com.amazonaws.context#NeighborNodeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.neighbor_node

NeighborNodeList: TypeAlias = list["capo_context.types.neighbor_node.NeighborNode"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> NeighborNodeList:
    import capo_context.types.neighbor_node

    out: NeighborNodeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.neighbor_node._deserialize_cbor(item))
    return out


def _redact_sensitive(value: NeighborNodeList) -> list[Any]:
    import capo_context.types.neighbor_node

    return [capo_context.types.neighbor_node._redact_sensitive(item) for item in value]
