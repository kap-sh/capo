"""Generated from Smithy shape ``com.amazonaws.ec2#MetadataDefaultHttpTokensState``."""

from typing import Literal, TypeAlias

MetadataDefaultHttpTokensState: TypeAlias = Literal[
    "optional",
    "required",
    "no-preference",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: MetadataDefaultHttpTokensState) -> str:
    return value


def _serialize_ec2_query(
    value: MetadataDefaultHttpTokensState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
