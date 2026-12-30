"""Generated from Smithy shape ``com.amazonaws.redshift#NamespaceRegistrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

NamespaceRegistrationStatus: TypeAlias = Literal[
    "Registering",
    "Deregistering",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> NamespaceRegistrationStatus:
    return cast(NamespaceRegistrationStatus, text)


def deserialize_query(el: Element) -> NamespaceRegistrationStatus:
    return from_query_text(el.text or "")
