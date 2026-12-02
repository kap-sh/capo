"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ForkPullRequestAcceptanceOutcome``."""

from typing import Literal, TypeAlias, cast

ForkPullRequestAcceptanceOutcome: TypeAlias = Literal[
    "ACCEPTED",
    "ALREADY_ACCEPTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ForkPullRequestAcceptanceOutcome) -> str:
    return value


def deserialize_json(data: str) -> ForkPullRequestAcceptanceOutcome:
    return cast(ForkPullRequestAcceptanceOutcome, data)
