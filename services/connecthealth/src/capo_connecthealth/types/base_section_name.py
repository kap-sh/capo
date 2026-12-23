"""Generated from Smithy shape ``com.amazonaws.connecthealth#BaseSectionName``."""

from typing import Literal, TypeAlias, cast

BaseSectionName: TypeAlias = Literal[
    "CHIEF_COMPLAINT",
    "HISTORY_OF_PRESENT_ILLNESS",
    "REVIEW_OF_SYSTEMS",
    "PAST_MEDICAL_HISTORY",
    "PAST_FAMILY_HISTORY",
    "PAST_SOCIAL_HISTORY",
    "PHYSICAL_EXAMINATION",
    "DIAGNOSTIC_TESTING",
    "ASSESSMENT",
    "PLAN",
    "DATA",
    "GOAL",
    "PROGRESS",
    "INTERVENTION",
    "RESPONSE",
    "SITUATION",
    "BEHAVIOR",
    "SUBJECTIVE",
    "OBJECTIVE",
]


# --- restJson1 ser/de ---
def serialize_json(value: BaseSectionName) -> str:
    return value


def deserialize_json(data: str) -> BaseSectionName:
    return cast(BaseSectionName, data)
