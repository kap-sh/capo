"""Generated from Smithy shape ``com.amazonaws.redshift#AuthorizationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

AuthorizationStatus: TypeAlias = Literal[
    "Authorized",
    "Revoking",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AuthorizationStatus:
    return cast(AuthorizationStatus, text)


def _deserialize_query(el: Element) -> AuthorizationStatus:
    return _from_query_text(el.text or "")
