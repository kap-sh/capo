"""Generated from Smithy shape ``com.amazonaws.rds#AuditPolicyState``."""

from typing import Literal, TypeAlias

AuditPolicyState: TypeAlias = Literal[
    "locked",
    "unlocked",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AuditPolicyState) -> str:
    return value


def _serialize_query(
    value: AuditPolicyState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
