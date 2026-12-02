"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenSubjectModeType``."""

from typing import Literal, TypeAlias, cast

from capo_sts._protocol.xml import Element

webIdentityTokenSubjectModeType: TypeAlias = Literal[
    "AWSIdentity",
    "OriginIdentity",
]


# --- awsQuery ser/de ---
def to_query_text(value: webIdentityTokenSubjectModeType) -> str:
    return value


def from_query_text(text: str) -> webIdentityTokenSubjectModeType:
    return cast(webIdentityTokenSubjectModeType, text)


def serialize_query(
    value: webIdentityTokenSubjectModeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> webIdentityTokenSubjectModeType:
    return from_query_text(el.text or "")
