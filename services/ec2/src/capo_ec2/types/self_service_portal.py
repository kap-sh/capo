"""Generated from Smithy shape ``com.amazonaws.ec2#SelfServicePortal``."""

from typing import Literal, TypeAlias

SelfServicePortal: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SelfServicePortal) -> str:
    return value


def _serialize_ec2_query(
    value: SelfServicePortal, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
