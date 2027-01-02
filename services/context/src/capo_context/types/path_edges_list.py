"""Generated from Smithy shape ``com.amazonaws.context#PathEdgesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.path_edge

PathEdgesList: TypeAlias = list["capo_context.types.path_edge.PathEdge"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PathEdgesList:
    import capo_context.types.path_edge

    out: PathEdgesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.path_edge._deserialize_cbor(item))
    return out


def _redact_sensitive(value: PathEdgesList) -> list[Any]:
    import capo_context.types.path_edge

    return [capo_context.types.path_edge._redact_sensitive(item) for item in value]
