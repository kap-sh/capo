"""Generated from Smithy shape ``com.amazonaws.mpa#FilterField``."""

from typing import Literal, TypeAlias

FilterField: TypeAlias = Literal[
    "ActionName",
    "ApprovalTeamName",
    "VotingTime",
    "Vote",
    "SessionStatus",
    "InitiationTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterField) -> str:
    return value
