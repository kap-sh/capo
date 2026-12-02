"""Generated from Smithy shape ``com.amazonaws.context#TaskSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.task_summary

TaskSummaryList: TypeAlias = list["capo_context.types.task_summary.TaskSummary"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskSummaryList) -> list:
    import capo_context.types.task_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.task_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskSummaryList:
    import capo_context.types.task_summary

    out: TaskSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.task_summary.deserialize_cbor(item))
    return out


def redact_sensitive(value: TaskSummaryList) -> list[Any]:
    import capo_context.types.task_summary

    return [capo_context.types.task_summary.redact_sensitive(item) for item in value]
