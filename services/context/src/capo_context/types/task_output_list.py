"""Generated from Smithy shape ``com.amazonaws.context#TaskOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.task_output

TaskOutputList: TypeAlias = list["capo_context.types.task_output.TaskOutput"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskOutputList) -> list:
    import capo_context.types.task_output

    out: list = []
    for item in value:
        out.append(capo_context.types.task_output.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskOutputList:
    import capo_context.types.task_output

    out: TaskOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.task_output.deserialize_cbor(item))
    return out
