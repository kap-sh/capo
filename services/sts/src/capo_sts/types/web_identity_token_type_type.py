"""Generated from Smithy shape ``com.amazonaws.sts#webIdentityTokenTypeType``."""

from typing import Literal, TypeAlias, cast

from capo_sts._protocol.xml import Element

webIdentityTokenTypeType: TypeAlias = Literal[
    "AWSIdentity",
    "JWT_SVID",
]


# --- awsQuery ser/de ---
def to_query_text(value: webIdentityTokenTypeType) -> str:
    return value


def from_query_text(text: str) -> webIdentityTokenTypeType:
    return cast(webIdentityTokenTypeType, text)


def serialize_query(
    value: webIdentityTokenTypeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> webIdentityTokenTypeType:
    return from_query_text(el.text or "")
