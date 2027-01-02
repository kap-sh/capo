"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthTokenUpdateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

AuthTokenUpdateStatus: TypeAlias = Literal[
    "SETTING",
    "ROTATING",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AuthTokenUpdateStatus:
    return cast(AuthTokenUpdateStatus, text)


def _deserialize_query(el: Element) -> AuthTokenUpdateStatus:
    return _from_query_text(el.text or "")
