"""Generated from Smithy shape ``com.amazonaws.ec2#SnapshotLocationEnum``."""

from typing import Literal, TypeAlias

SnapshotLocationEnum: TypeAlias = Literal[
    "regional",
    "local",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SnapshotLocationEnum) -> str:
    return value


def _serialize_ec2_query(
    value: SnapshotLocationEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
