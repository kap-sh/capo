"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#TemplateOwner``."""

from typing import Literal, TypeAlias, cast

TemplateOwner: TypeAlias = Literal[
    "CUSTOMER",
    "AWS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateOwner) -> str:
    return value


def _deserialize_json(data: str) -> TemplateOwner:
    return cast(TemplateOwner, data)
