"""Generated from Smithy shape ``com.amazonaws.context#ChangeSetOperation``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.delete_operation
    import capo_context.types.put_operation
    import capo_context.types.update_operation


class ChangeSetOperationPutMember(TypedDict, closed=True):
    put: "capo_context.types.put_operation.PutOperation"


class ChangeSetOperationUpdateMember(TypedDict, closed=True):
    update: "capo_context.types.update_operation.UpdateOperation"


class ChangeSetOperationDeleteMember(TypedDict, closed=True):
    delete: "capo_context.types.delete_operation.DeleteOperation"


ChangeSetOperation: TypeAlias = (
    ChangeSetOperationPutMember
    | ChangeSetOperationUpdateMember
    | ChangeSetOperationDeleteMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ChangeSetOperation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ChangeSetOperation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "put" in value:
        import capo_context.types.put_operation

        return {"put": capo_context.types.put_operation._serialize_cbor(value["put"])}
    elif "update" in value:
        import capo_context.types.update_operation

        return {
            "update": capo_context.types.update_operation._serialize_cbor(
                value["update"]
            )
        }
    elif "delete" in value:
        import capo_context.types.delete_operation

        return {
            "delete": capo_context.types.delete_operation._serialize_cbor(
                value["delete"]
            )
        }
    else:
        raise SerializationError("ChangeSetOperation: no variant present")


def _deserialize_cbor(data: dict) -> ChangeSetOperation:
    if data.get("put") is not None:
        import capo_context.types.put_operation

        return {"put": capo_context.types.put_operation._deserialize_cbor(data["put"])}
    elif data.get("update") is not None:
        import capo_context.types.update_operation

        return {
            "update": capo_context.types.update_operation._deserialize_cbor(
                data["update"]
            )
        }
    elif data.get("delete") is not None:
        import capo_context.types.delete_operation

        return {
            "delete": capo_context.types.delete_operation._deserialize_cbor(
                data["delete"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ChangeSetOperation: no recognized variant key")


def _redact_sensitive(value: ChangeSetOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "put" in value:
        import capo_context.types.put_operation

        out["put"] = capo_context.types.put_operation._redact_sensitive(value["put"])
    if "update" in value:
        import capo_context.types.update_operation

        out["update"] = capo_context.types.update_operation._redact_sensitive(
            value["update"]
        )
    if "delete" in value:
        import capo_context.types.delete_operation

        out["delete"] = capo_context.types.delete_operation._redact_sensitive(
            value["delete"]
        )
    return out
