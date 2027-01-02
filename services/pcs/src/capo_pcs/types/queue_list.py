"""Generated from Smithy shape ``com.amazonaws.pcs#QueueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pcs.types.queue_summary

QueueList: TypeAlias = list["capo_pcs.types.queue_summary.QueueSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> QueueList:
    import capo_pcs.types.queue_summary

    out: QueueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pcs.types.queue_summary._deserialize_aws_json_1_0(item))
    return out
