"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_task

DataRepositoryTasks: TypeAlias = list[
    "capo_fsx.types.data_repository_task.DataRepositoryTask"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataRepositoryTasks:
    import capo_fsx.types.data_repository_task

    out: DataRepositoryTasks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.data_repository_task._deserialize_aws_json_1_1(item))
    return out
