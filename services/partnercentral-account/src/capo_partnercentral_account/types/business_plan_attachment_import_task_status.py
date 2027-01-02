"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanAttachmentImportTaskStatus``."""

from typing import Literal, TypeAlias, cast

BusinessPlanAttachmentImportTaskStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "SUCCEEDED",
    "FAILED",
    "CANCELED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BusinessPlanAttachmentImportTaskStatus:
    return cast(BusinessPlanAttachmentImportTaskStatus, data)
