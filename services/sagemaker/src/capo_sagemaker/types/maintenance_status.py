"""Generated from Smithy shape ``com.amazonaws.sagemaker#MaintenanceStatus``."""

from typing import Literal, TypeAlias, cast

MaintenanceStatus: TypeAlias = Literal[
    "MaintenanceInProgress",
    "MaintenanceComplete",
    "MaintenanceFailed",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> MaintenanceStatus:
    return cast(MaintenanceStatus, data)
