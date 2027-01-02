"""Generated from Smithy shape ``com.amazonaws.ec2#CallerRole``."""

from typing import Literal, TypeAlias

CallerRole: TypeAlias = Literal[
    "odcr-owner",
    "unused-reservation-billing-owner",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: CallerRole) -> str:
    return value


def _serialize_ec2_query(
    value: CallerRole, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
