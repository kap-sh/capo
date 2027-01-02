"""Generated from Smithy shape ``com.amazonaws.ec2#SupportabilityMarketType``."""

from typing import Literal, TypeAlias

SupportabilityMarketType: TypeAlias = Literal[
    "on-demand",
    "spot",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SupportabilityMarketType) -> str:
    return value


def _serialize_ec2_query(
    value: SupportabilityMarketType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
