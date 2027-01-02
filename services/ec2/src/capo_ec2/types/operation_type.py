"""Generated from Smithy shape ``com.amazonaws.ec2#OperationType``."""

from typing import Literal, TypeAlias

OperationType: TypeAlias = Literal[
    "add",
    "remove",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: OperationType) -> str:
    return value


def _serialize_ec2_query(
    value: OperationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
