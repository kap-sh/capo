"""Generated from Smithy shape ``com.amazonaws.cloudformation#IdentityProvider``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

IdentityProvider: TypeAlias = Literal[
    "AWS_Marketplace",
    "GitHub",
    "Bitbucket",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> IdentityProvider:
    return cast(IdentityProvider, text)


def _deserialize_query(el: Element) -> IdentityProvider:
    return _from_query_text(el.text or "")
