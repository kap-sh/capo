"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthTokenUpdateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

AuthTokenUpdateStatus: TypeAlias = Literal[
    "SETTING",
    "ROTATING",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AuthTokenUpdateStatus:
    return cast(AuthTokenUpdateStatus, text)


def deserialize_query(el: Element) -> AuthTokenUpdateStatus:
    return from_query_text(el.text or "")
