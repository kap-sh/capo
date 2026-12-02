"""Generated from Smithy shape ``com.amazonaws.context#TaskOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.change_set_reference


class TaskOutputChangeSetMember(TypedDict, closed=True):
    changeSet: "capo_context.types.change_set_reference.ChangeSetReference"


TaskOutput: TypeAlias = TaskOutputChangeSetMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskOutput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TaskOutput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "changeSet" in value:
        import capo_context.types.change_set_reference

        return {
            "changeSet": capo_context.types.change_set_reference.serialize_cbor(
                value["changeSet"]
            )
        }
    else:
        raise SerializationError("TaskOutput: no variant present")


def deserialize_cbor(data: dict) -> TaskOutput:
    if data.get("changeSet") is not None:
        import capo_context.types.change_set_reference

        return {
            "changeSet": capo_context.types.change_set_reference.deserialize_cbor(
                data["changeSet"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TaskOutput: no recognized variant key")
