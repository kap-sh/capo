"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#UpdateCampaignAction``."""

from typing import Literal, TypeAlias

UpdateCampaignAction: TypeAlias = Literal[
    "APPROVE",
    "SUSPEND",
    "RESUME",
    "UPDATE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateCampaignAction) -> str:
    return value
