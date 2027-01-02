"""Generated from Smithy shape ``com.amazonaws.context#EdgeIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.generic_node_id

EdgeIdentifier = TypedDict(
    "EdgeIdentifier",
    {
        "from": "capo_context.types.generic_node_id.GenericNodeId",
        "to": "capo_context.types.generic_node_id.GenericNodeId",
    },
    closed=True,
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EdgeIdentifier) -> dict:
    out: dict = {}
    out["from"] = value["from"]
    out["to"] = value["to"]
    return out


def _deserialize_cbor(data: dict) -> EdgeIdentifier:
    out: EdgeIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("from") is not None:
        out["from"] = data["from"]
    else:
        out["from"] = ""
    if data.get("to") is not None:
        out["to"] = data["to"]
    else:
        out["to"] = ""
    return out
