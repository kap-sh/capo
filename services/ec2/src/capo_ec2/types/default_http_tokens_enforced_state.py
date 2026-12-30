"""Generated from Smithy shape ``com.amazonaws.ec2#DefaultHttpTokensEnforcedState``."""

from typing import Literal, TypeAlias

DefaultHttpTokensEnforcedState: TypeAlias = Literal[
    "disabled",
    "enabled",
    "no-preference",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: DefaultHttpTokensEnforcedState) -> str:
    return value


def serialize_ec2_query(
    value: DefaultHttpTokensEnforcedState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
