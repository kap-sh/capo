"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateStatus``."""

from typing import Literal, TypeAlias, cast

TaskTemplateStatus: TypeAlias = Literal[
    "ACTIVE",
    "INACTIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateStatus) -> str:
    return value


def _deserialize_json(data: str) -> TaskTemplateStatus:
    return cast(TaskTemplateStatus, data)
