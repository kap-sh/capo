"""Generated from Smithy shape ``com.amazonaws.deadline#MembershipResourceType``."""

from typing import Literal, TypeAlias

MembershipResourceType: TypeAlias = Literal[
    "FARM",
    "QUEUE",
    "FLEET",
    "JOB",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MembershipResourceType) -> str:
    return value
