"""Generated from Smithy shape ``com.amazonaws.continuum#NotPursuedReason``."""

from typing import Literal, TypeAlias, cast

"""Why Continuum did not pursue a finding. Present only on findings that are returned, so in practice on a finding submitted with CreateCodeFinding, with reason FOCUS_MODE. Clients must tolerate values added in the future."""
NotPursuedReason: TypeAlias = Literal[
    "FOCUS_MODE",
    "ISSUE_BUDGET",
]


# --- restJson1 ser/de ---
def serialize_json(value: NotPursuedReason) -> str:
    return value


def deserialize_json(data: str) -> NotPursuedReason:
    return cast(NotPursuedReason, data)
