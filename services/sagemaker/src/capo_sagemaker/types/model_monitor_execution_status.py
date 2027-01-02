"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorExecutionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of an execution of a model monitor configuration.</p>"""
ModelMonitorExecutionStatus: TypeAlias = Literal[
    "Pending",
    "InProgress",
    "Completed",
    "Failed",
    "Stopping",
    "Stopped",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMonitorExecutionStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ModelMonitorExecutionStatus:
    return cast(ModelMonitorExecutionStatus, data)
