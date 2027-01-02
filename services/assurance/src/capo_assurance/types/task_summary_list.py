"""Generated from Smithy shape ``com.amazonaws.assurance#TaskSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task_summary

TaskSummaryList: TypeAlias = list["capo_assurance.types.task_summary.TaskSummary"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TaskSummaryList:
    import capo_assurance.types.task_summary

    out: TaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task_summary._deserialize_cbor(item))
    return out
