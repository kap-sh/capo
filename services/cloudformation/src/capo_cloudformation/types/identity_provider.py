"""Generated from Smithy shape ``com.amazonaws.cloudformation#IdentityProvider``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

IdentityProvider: TypeAlias = Literal[
    "AWS_Marketplace",
    "GitHub",
    "Bitbucket",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> IdentityProvider:
    return cast(IdentityProvider, text)


def deserialize_query(el: Element) -> IdentityProvider:
    return from_query_text(el.text or "")
