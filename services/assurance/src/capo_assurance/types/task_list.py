"""Generated from Smithy shape ``com.amazonaws.assurance#TaskList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task

TaskList: TypeAlias = list["capo_assurance.types.task.Task"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskList) -> list:
    import capo_assurance.types.task

    out: list = []
    for item in value:
        out.append(capo_assurance.types.task.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskList:
    import capo_assurance.types.task

    out: TaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task.deserialize_cbor(item))
    return out


def redact_sensitive(value: TaskList) -> list[Any]:
    import capo_assurance.types.task

    return [capo_assurance.types.task.redact_sensitive(item) for item in value]
