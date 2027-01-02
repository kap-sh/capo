"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringJobDefinitionSortKey``."""

from typing import Literal, TypeAlias

MonitoringJobDefinitionSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringJobDefinitionSortKey) -> str:
    return value
