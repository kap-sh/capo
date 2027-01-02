"""Generated from Smithy shape ``com.amazonaws.iam#PolicyIdentifierPolicyType``."""

from typing import Literal, TypeAlias

PolicyIdentifierPolicyType: TypeAlias = Literal[
    "inline",
    "aws-managed",
    "user-managed",
    "permission-boundary",
    "scp",
    "rcp",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PolicyIdentifierPolicyType) -> str:
    return value


def _serialize_query(
    value: PolicyIdentifierPolicyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
