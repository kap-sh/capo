"""Generated from Smithy shape ``com.amazonaws.quicksight#PrincipalType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of an Amazon Quick Sight principal.</p>"""
PrincipalType: TypeAlias = Literal[
    "USER",
    "GROUP",
    "ACCOUNT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalType) -> str:
    return value


def _deserialize_json(data: str) -> PrincipalType:
    return cast(PrincipalType, data)
