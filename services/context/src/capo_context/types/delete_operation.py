"""Generated from Smithy shape ``com.amazonaws.context#DeleteOperation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.entity
    import capo_context.types.metadata


class DeleteOperation(TypedDict, closed=True):
    entity: "capo_context.types.entity.Entity"
    """<p>The node or edge to remove.</p>"""
    properties: NotRequired["capo_context.types.metadata.Metadata"]
    """<p>An edge delete requires <code>edgeType</code>, which with the two node IDs names the edge. A node delete ignores <code>properties</code> on input, so a listed delete can be sent back. A property value over the <code>Metadata</code> input limit (a long list property of the deleted node) is refused before it is ignored. <code>ListChangeSetOperations</code> returns the properties the entity had when the change was made: a node's <code>nodeType</code> and <code>nodeName</code>, an edge's <code>edgeType</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteOperation) -> dict:
    out: dict = {}
    import capo_context.types.entity

    out["entity"] = capo_context.types.entity._serialize_cbor(value["entity"])
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._serialize_cbor(
            value["properties"]
        )
    return out


def _deserialize_cbor(data: dict) -> DeleteOperation:
    out: DeleteOperation = {}  # type: ignore[typeddict-item]
    if data.get("entity") is not None:
        import capo_context.types.entity

        out["entity"] = capo_context.types.entity._deserialize_cbor(data["entity"])
    else:
        out["entity"] = {"$unknown": {"name": ""}}
    if data.get("properties") is not None:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._deserialize_cbor(
            data["properties"]
        )
    return out


def _redact_sensitive(value: DeleteOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._redact_sensitive(
            value["properties"]
        )
    return out
