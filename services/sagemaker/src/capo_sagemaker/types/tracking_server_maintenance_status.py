"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrackingServerMaintenanceStatus``."""

from typing import Literal, TypeAlias, cast

TrackingServerMaintenanceStatus: TypeAlias = Literal[
    "MaintenanceInProgress",
    "MaintenanceComplete",
    "MaintenanceFailed",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> TrackingServerMaintenanceStatus:
    return cast(TrackingServerMaintenanceStatus, data)
