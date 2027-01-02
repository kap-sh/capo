"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingStatisticType``."""

from typing import Literal, TypeAlias

FindingStatisticType: TypeAlias = Literal["COUNT_BY_SEVERITY",]


# --- restJson1 ser/de ---
def _serialize_json(value: FindingStatisticType) -> str:
    return value
