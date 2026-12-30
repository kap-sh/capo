"""Generated from Smithy shape ``com.amazonaws.redshift#AuthorizationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

AuthorizationStatus: TypeAlias = Literal[
    "Authorized",
    "Revoking",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AuthorizationStatus:
    return cast(AuthorizationStatus, text)


def deserialize_query(el: Element) -> AuthorizationStatus:
    return from_query_text(el.text or "")
