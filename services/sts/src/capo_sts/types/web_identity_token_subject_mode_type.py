"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenSubjectModeType``."""

from typing import Literal, TypeAlias

webIdentityTokenSubjectModeType: TypeAlias = Literal[
    "AWSIdentity",
    "OriginIdentity",
]


# --- awsQuery ser/de ---
def _to_query_text(value: webIdentityTokenSubjectModeType) -> str:
    return value


def _serialize_query(
    value: webIdentityTokenSubjectModeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
