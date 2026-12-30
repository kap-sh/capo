"""Generated from Smithy shape ``com.amazonaws.ec2#VerificationMethod``."""

from typing import Literal, TypeAlias

VerificationMethod: TypeAlias = Literal[
    "remarks-x509",
    "dns-token",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VerificationMethod) -> str:
    return value


def serialize_ec2_query(
    value: VerificationMethod, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
