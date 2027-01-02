"""Generated from Smithy shape ``com.amazonaws.context#PathEdge``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import capo_context.types.edge_identifier
    import capo_context.types.metadata


class PathEdge(TypedDict, closed=True):
    edge_id: "capo_context.types.edge_identifier.EdgeIdentifier"
    """<p>Edge identity: the (from, to) node pair. Edges have no standalone ID. The edge type, <code>edgeType</code>, is carried in properties.</p>"""
    properties: NotRequired["capo_context.types.metadata.Metadata"]
    """<p>Arbitrary key-value properties stored on this edge.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PathEdge:
    out: PathEdge = {}  # type: ignore[typeddict-item]
    if data.get("edgeId") is not None:
        import capo_context.types.edge_identifier

        out["edge_id"] = capo_context.types.edge_identifier._deserialize_cbor(
            data["edgeId"]
        )
    else:
        raise DeserializationError("PathEdge.edge_id required")
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._deserialize_cbor(
            data["properties"]
        )
    return out


def _redact_sensitive(value: PathEdge) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._redact_sensitive(
            value["properties"]
        )
    return out
