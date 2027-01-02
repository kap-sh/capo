"""Generated from Smithy shape ``com.amazonaws.context#UpdateOperation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.entity
    import capo_context.types.metadata


class UpdateOperation(TypedDict, closed=True):
    entity: "capo_context.types.entity.Entity"
    """<p>The node or edge to change. A node's ID is built from its <code>nodeType</code> and identity properties, so <code>entity.nodeId</code> is a placeholder that must differ for each node in one write.</p>"""
    properties: "capo_context.types.metadata.Metadata"
    """<p>The properties to set, up to 50. <code>{}</code> when there are none. <code>ListChangeSetOperations</code> lists them as it lists those of <code>PutOperation</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateOperation) -> dict:
    out: dict = {}
    import capo_context.types.entity

    out["entity"] = capo_context.types.entity._serialize_cbor(value["entity"])
    import capo_context.types.metadata

    out["properties"] = capo_context.types.metadata._serialize_cbor(value["properties"])
    return out


def _deserialize_cbor(data: dict) -> UpdateOperation:
    out: UpdateOperation = {}  # type: ignore[typeddict-item]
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
    else:
        out["properties"] = {}
    return out


def _redact_sensitive(value: UpdateOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "properties" in value:
        import capo_context.types.metadata

        out["properties"] = capo_context.types.metadata._redact_sensitive(
            value["properties"]
        )
    return out
