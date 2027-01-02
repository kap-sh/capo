"""Generated from Smithy shape ``com.amazonaws.elasticache#AuthenticationType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

AuthenticationType: TypeAlias = Literal[
    "password",
    "no-password",
    "iam",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AuthenticationType:
    return cast(AuthenticationType, text)


def _deserialize_query(el: Element) -> AuthenticationType:
    return _from_query_text(el.text or "")
