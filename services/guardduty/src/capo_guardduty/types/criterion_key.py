"""Generated from Smithy shape ``com.amazonaws.guardduty#CriterionKey``."""

from typing import Literal, TypeAlias

CriterionKey: TypeAlias = Literal[
    "EC2_INSTANCE_ARN",
    "SCAN_ID",
    "ACCOUNT_ID",
    "GUARDDUTY_FINDING_ID",
    "SCAN_START_TIME",
    "SCAN_STATUS",
    "SCAN_TYPE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CriterionKey) -> str:
    return value
