"""Generated from Smithy shape ``com.amazonaws.assurance#TaskKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task_key

TaskKeyList: TypeAlias = list["capo_assurance.types.task_key.TaskKey"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskKeyList) -> list:
    import capo_assurance.types.task_key

    out: list = []
    for item in value:
        out.append(capo_assurance.types.task_key.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskKeyList:
    import capo_assurance.types.task_key

    out: TaskKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task_key.deserialize_cbor(item))
    return out
