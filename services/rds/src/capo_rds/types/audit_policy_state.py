"""Generated from Smithy shape ``com.amazonaws.rds#AuditPolicyState``."""

from typing import Literal, TypeAlias

AuditPolicyState: TypeAlias = Literal[
    "locked",
    "unlocked",
]


# --- awsQuery ser/de ---
def to_query_text(value: AuditPolicyState) -> str:
    return value


def serialize_query(
    value: AuditPolicyState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
