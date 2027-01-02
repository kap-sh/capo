"""Generated from Smithy shape ``com.amazonaws.auditmanager#ObjectTypeEnum``."""

from typing import Literal, TypeAlias, cast

ObjectTypeEnum: TypeAlias = Literal[
    "ASSESSMENT",
    "CONTROL_SET",
    "CONTROL",
    "DELEGATION",
    "ASSESSMENT_REPORT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ObjectTypeEnum:
    return cast(ObjectTypeEnum, data)
