"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InferenceSchedulerStatus``."""

from typing import Literal, TypeAlias, cast

InferenceSchedulerStatus: TypeAlias = Literal[
    "PENDING",
    "RUNNING",
    "STOPPING",
    "STOPPED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InferenceSchedulerStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> InferenceSchedulerStatus:
    return cast(InferenceSchedulerStatus, data)
