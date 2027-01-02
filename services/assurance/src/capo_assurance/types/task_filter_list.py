"""Generated from Smithy shape ``com.amazonaws.assurance#TaskFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task_filter

TaskFilterList: TypeAlias = list["capo_assurance.types.task_filter.TaskFilter"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskFilterList) -> list:
    import capo_assurance.types.task_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.task_filter._serialize_cbor(item))
    return out
