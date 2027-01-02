"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTaskFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_task_filter_value

DataRepositoryTaskFilterValues: TypeAlias = list[
    "capo_fsx.types.data_repository_task_filter_value.DataRepositoryTaskFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataRepositoryTaskFilterValues) -> list:
    return list(value)
