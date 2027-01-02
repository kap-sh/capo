"""Generated from Smithy shape ``com.amazonaws.ses#IdentityType``."""

from typing import Literal, TypeAlias

IdentityType: TypeAlias = Literal[
    "EmailAddress",
    "Domain",
]


# --- awsQuery ser/de ---
def _to_query_text(value: IdentityType) -> str:
    return value


def _serialize_query(
    value: IdentityType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
