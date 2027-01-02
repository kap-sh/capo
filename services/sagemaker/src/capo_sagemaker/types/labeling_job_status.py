"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobStatus``."""

from typing import Literal, TypeAlias, cast

LabelingJobStatus: TypeAlias = Literal[
    "Initializing",
    "InProgress",
    "Completed",
    "Failed",
    "Stopping",
    "Stopped",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LabelingJobStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LabelingJobStatus:
    return cast(LabelingJobStatus, data)
