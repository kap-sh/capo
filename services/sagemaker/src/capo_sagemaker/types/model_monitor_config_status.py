"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMonitorConfigStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a model monitor configuration.</p>"""
ModelMonitorConfigStatus: TypeAlias = Literal[
    "Creating",
    "Active",
    "Inactive",
    "Updating",
    "Deleting",
    "Failed",
    "DeleteFailed",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ModelMonitorConfigStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ModelMonitorConfigStatus:
    return cast(ModelMonitorConfigStatus, data)
