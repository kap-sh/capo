"""Generated from Smithy shape ``com.amazonaws.assurance#TaskFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task_filter

TaskFilterList: TypeAlias = list["capo_assurance.types.task_filter.TaskFilter"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskFilterList) -> list:
    import capo_assurance.types.task_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.task_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskFilterList:
    import capo_assurance.types.task_filter

    out: TaskFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task_filter.deserialize_cbor(item))
    return out
