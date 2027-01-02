"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceCreationType``."""

from typing import Literal, TypeAlias

NetworkInterfaceCreationType: TypeAlias = Literal[
    "efa",
    "efa-only",
    "branch",
    "trunk",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: NetworkInterfaceCreationType) -> str:
    return value


def _serialize_ec2_query(
    value: NetworkInterfaceCreationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
