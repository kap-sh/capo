"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringAlertHistorySortKey``."""

from typing import Literal, TypeAlias

MonitoringAlertHistorySortKey: TypeAlias = Literal[
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MonitoringAlertHistorySortKey) -> str:
    return value
