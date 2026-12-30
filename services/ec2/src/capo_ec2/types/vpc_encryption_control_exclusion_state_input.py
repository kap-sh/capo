"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControlExclusionStateInput``."""

from typing import Literal, TypeAlias

VpcEncryptionControlExclusionStateInput: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VpcEncryptionControlExclusionStateInput) -> str:
    return value


def serialize_ec2_query(
    value: VpcEncryptionControlExclusionStateInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
