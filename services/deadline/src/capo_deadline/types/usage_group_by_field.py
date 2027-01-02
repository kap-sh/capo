"""Generated from Smithy shape ``com.amazonaws.deadline#UsageGroupByField``."""

from typing import Literal, TypeAlias

UsageGroupByField: TypeAlias = Literal[
    "QUEUE_ID",
    "FLEET_ID",
    "JOB_ID",
    "USER_ID",
    "USAGE_TYPE",
    "INSTANCE_TYPE",
    "LICENSE_PRODUCT",
    "REGION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageGroupByField) -> str:
    return value
