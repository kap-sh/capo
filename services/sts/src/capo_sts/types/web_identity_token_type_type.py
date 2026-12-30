"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenTypeType``."""

from typing import Literal, TypeAlias

webIdentityTokenTypeType: TypeAlias = Literal[
    "AWSIdentity",
    "JWT_SVID",
]


# --- awsQuery ser/de ---
def to_query_text(value: webIdentityTokenTypeType) -> str:
    return value


def serialize_query(
    value: webIdentityTokenTypeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
