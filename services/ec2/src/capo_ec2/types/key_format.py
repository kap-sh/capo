"""Generated from Smithy shape ``com.amazonaws.ec2#KeyFormat``."""

from typing import Literal, TypeAlias

KeyFormat: TypeAlias = Literal[
    "pem",
    "ppk",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: KeyFormat) -> str:
    return value


def serialize_ec2_query(
    value: KeyFormat, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
