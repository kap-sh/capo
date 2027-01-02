"""Generated from Smithy shape ``com.amazonaws.context#PutOperation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.entity
    import capo_context.types.metadata


class PutOperation(TypedDict, closed=True):
    entity: NotRequired["capo_context.types.entity.Entity"]
    """<p>Names the edge to write in <code>entity.edgeId</code>. Required for an edge. Omit it to write a node: a node's ID comes from its properties, so AWS Context ignores <code>entity.nodeId</code>. <code>ListChangeSetOperations</code> returns a node put's <code>entity.nodeId</code> as a placeholder of the form <code>~operations/&lt;index&gt;</code>, which isn't the node's ID in the agent context.</p>"""
    properties: "capo_context.types.metadata.Metadata"
    """<p>Up to 50 properties. <code>{}</code> when there are none. A node requires <code>nodeType</code>. An edge requires <code>edgeType</code>. <code>ListChangeSetOperations</code> returns the operation's properties as stored, plus <code>edgeType</code> on an edge and the recorded <code>nodeType</code> / <code>nodeName</code> on a node (a written <code>nodeType</code>, or a name under <code>nodeName</code>, <code>name</code>, <code>title</code> or <code>displayName</code>, wins), in key order after those. AWS Context doesn't list stored keys that aren't customer content (<code>aws:*</code>, <code>~*</code>, and an edge's identity keys), or a property cut by the 50-entry cap. <code>UpdateChangeSet</code> cannot remove such an item.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutOperation) -> dict:
    out: dict = {}
    if "entity" in value:
        import capo_context.types.entity

        out["entity"] = capo_context.types.entity._serialize_cbor(value["entity"])
    import capo_context.types.metadata

    out["properties"] = capo_context.types.metadata._serialize_cbor(value["properties"])
    return out


def _deserialize_cbor(data: dict) -> PutOperation:
    out: PutOperation = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_context.types.entity

        out["entity"] = capo_context.types.entity._deserialize_cbor(data["entity"])
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._deserialize_cbor(
            data["properties"]
        )
    else:
        out["properties"] = {}
    return out


def _redact_sensitive(value: PutOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._redact_sensitive(
            value["properties"]
        )
    return out
