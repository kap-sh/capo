"""Generated from Smithy shape ``com.amazonaws.context#TraversalStrategy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.edge_type_list
    import capo_context.types.traversal_direction


class TraversalStrategy(TypedDict, closed=True):
    edge_types: NotRequired["capo_context.types.edge_type_list.EdgeTypeList"]
    """<p>Edge types to follow. When omitted, all edge types are traversed.</p>"""
    direction: "capo_context.types.traversal_direction.TraversalDirection"
    """<p>Direction of edge traversal.</p> <p>Valid values:</p> <ul> <li> <p> <code>OUTGOING</code> - Follow edges pointing away from the current node (source -&gt; target).</p> </li> <li> <p> <code>INCOMING</code> - Follow edges pointing toward the current node (target -&gt; source).</p> </li> <li> <p> <code>BOTH</code> - Follow edges in both directions.</p> </li> </ul>"""
    max_depth: "int"
    """<p>The maximum traversal depth from the seed node, from 1 to 3.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraversalStrategy) -> dict:
    out: dict = {}
    if "edge_types" in value:
        import capo_context.types.edge_type_list

        out["edgeTypes"] = capo_context.types.edge_type_list.serialize_cbor(
            value["edge_types"]
        )
    import capo_context.types.traversal_direction

    out["direction"] = capo_context.types.traversal_direction.serialize_cbor(
        value["direction"]
    )
    out["maxDepth"] = value["max_depth"]
    return out


def deserialize_cbor(data: dict) -> TraversalStrategy:
    out: TraversalStrategy = {}  # type: ignore[typeddict-item]
    if data.get("edgeTypes") is not None:
        import capo_context.types.edge_type_list

        out["edge_types"] = capo_context.types.edge_type_list.deserialize_cbor(
            data["edgeTypes"]
        )
    if data.get("direction") is not None:
        import capo_context.types.traversal_direction

        out["direction"] = capo_context.types.traversal_direction.deserialize_cbor(
            data["direction"]
        )
    else:
        import typing

        out["direction"] = typing.cast(
            "capo_context.types.traversal_direction.TraversalDirection", ""
        )
    if data.get("maxDepth") is not None:
        out["max_depth"] = data["maxDepth"]
    else:
        out["max_depth"] = 0
    return out
