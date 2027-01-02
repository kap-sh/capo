"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#BatchLoadTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_write.types.batch_load_task

BatchLoadTaskList: TypeAlias = list[
    "capo_timestream_write.types.batch_load_task.BatchLoadTask"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchLoadTaskList:
    import capo_timestream_write.types.batch_load_task

    out: BatchLoadTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_write.types.batch_load_task._deserialize_aws_json_1_0(item)
        )
    return out
