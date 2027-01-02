"""Generated from Smithy shape ``com.amazonaws.context#Entity``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.edge_identifier
    import capo_context.types.generic_node_id


class EntityNodeIdMember(TypedDict, closed=True):
    nodeId: "capo_context.types.generic_node_id.GenericNodeId"


class EntityEdgeIdMember(TypedDict, closed=True):
    edgeId: "capo_context.types.edge_identifier.EdgeIdentifier"


Entity: TypeAlias = EntityNodeIdMember | EntityEdgeIdMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Entity) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Entity: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "nodeId" in value:
        return {"nodeId": value["nodeId"]}
    elif "edgeId" in value:
        import capo_context.types.edge_identifier

        return {
            "edgeId": capo_context.types.edge_identifier._serialize_cbor(
                value["edgeId"]
            )
        }
    else:
        raise SerializationError("Entity: no variant present")


def _deserialize_cbor(data: dict) -> Entity:
    if data.get("nodeId") is not None:
        return {"nodeId": data["nodeId"]}
    elif data.get("edgeId") is not None:
        import capo_context.types.edge_identifier

        return {
            "edgeId": capo_context.types.edge_identifier._deserialize_cbor(
                data["edgeId"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Entity: no recognized variant key")
