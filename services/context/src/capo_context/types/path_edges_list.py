"""Generated from Smithy shape ``com.amazonaws.context#PathEdgesList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.path_edge

PathEdgesList: TypeAlias = list["capo_context.types.path_edge.PathEdge"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PathEdgesList) -> list:
    import capo_context.types.path_edge

    out: list = []
    for item in value:
        out.append(capo_context.types.path_edge.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> PathEdgesList:
    import capo_context.types.path_edge

    out: PathEdgesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.path_edge.deserialize_cbor(item))
    return out


def redact_sensitive(value: PathEdgesList) -> list[Any]:
    import capo_context.types.path_edge

    return [capo_context.types.path_edge.redact_sensitive(item) for item in value]
