"""Generated from Smithy shape ``com.amazonaws.workdocs#PrincipalRoleType``."""

from typing import Literal, TypeAlias

PrincipalRoleType: TypeAlias = Literal[
    "VIEWER",
    "CONTRIBUTOR",
    "OWNER",
    "COOWNER",
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalRoleType) -> str:
    return value
