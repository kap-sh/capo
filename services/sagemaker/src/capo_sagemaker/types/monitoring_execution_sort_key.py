"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringExecutionSortKey``."""

from typing import Literal, TypeAlias

MonitoringExecutionSortKey: TypeAlias = Literal[
    "CreationTime",
    "ScheduledTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringExecutionSortKey) -> str:
    return value
