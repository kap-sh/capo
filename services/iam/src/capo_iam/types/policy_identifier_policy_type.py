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
def to_query_text(value: PolicyIdentifierPolicyType) -> str:
    return value


def serialize_query(
    value: PolicyIdentifierPolicyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
