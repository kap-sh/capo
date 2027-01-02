"""Generated from Smithy shape ``com.amazonaws.ec2#VpcEncryptionControlExclusionStateInput``."""

from typing import Literal, TypeAlias

VpcEncryptionControlExclusionStateInput: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VpcEncryptionControlExclusionStateInput) -> str:
    return value


def _serialize_ec2_query(
    value: VpcEncryptionControlExclusionStateInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
