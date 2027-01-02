"""Generated from Smithy shape ``com.amazonaws.ec2#EncryptionSupportOptionValue``."""

from typing import Literal, TypeAlias

EncryptionSupportOptionValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: EncryptionSupportOptionValue) -> str:
    return value


def _serialize_ec2_query(
    value: EncryptionSupportOptionValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
