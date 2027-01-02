"""Generated from Smithy shape ``com.amazonaws.ec2#VerificationMethod``."""

from typing import Literal, TypeAlias

VerificationMethod: TypeAlias = Literal[
    "remarks-x509",
    "dns-token",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VerificationMethod) -> str:
    return value


def _serialize_ec2_query(
    value: VerificationMethod, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
