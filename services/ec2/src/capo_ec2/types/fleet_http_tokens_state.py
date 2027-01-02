"""Generated from Smithy shape ``com.amazonaws.ec2#FleetHttpTokensState``."""

from typing import Literal, TypeAlias

FleetHttpTokensState: TypeAlias = Literal[
    "optional",
    "required",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetHttpTokensState) -> str:
    return value


def _serialize_ec2_query(
    value: FleetHttpTokensState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
