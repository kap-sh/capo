"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectionRuleDataSource``."""

from typing import Literal, TypeAlias, cast

DetectionRuleDataSource: TypeAlias = Literal[
    "CloudTrailManagementEvent",
    "RuntimeMonitoring",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DetectionRuleDataSource:
    return cast(DetectionRuleDataSource, data)
