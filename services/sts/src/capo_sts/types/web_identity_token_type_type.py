"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenTypeType``."""

from typing import Literal, TypeAlias

webIdentityTokenTypeType: TypeAlias = Literal[
    "AWSIdentity",
    "JWT_SVID",
]


# --- awsQuery ser/de ---
def _to_query_text(value: webIdentityTokenTypeType) -> str:
    return value


def _serialize_query(
    value: webIdentityTokenTypeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
