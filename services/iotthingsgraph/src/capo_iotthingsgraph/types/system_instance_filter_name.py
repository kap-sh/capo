"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceFilterName``."""

from typing import Literal, TypeAlias

SystemInstanceFilterName: TypeAlias = Literal[
    "SYSTEM_TEMPLATE_ID",
    "STATUS",
    "GREENGRASS_GROUP_NAME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SystemInstanceFilterName) -> str:
    return value
