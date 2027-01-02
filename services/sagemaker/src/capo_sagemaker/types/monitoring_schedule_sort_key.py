"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringScheduleSortKey``."""

from typing import Literal, TypeAlias

MonitoringScheduleSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringScheduleSortKey) -> str:
    return value
