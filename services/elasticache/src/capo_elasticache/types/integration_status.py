"""Generated from Smithy shape ``com.amazonaws.elasticache#IntegrationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

IntegrationStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabling",
    "disabling",
    "failed",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> IntegrationStatus:
    return cast(IntegrationStatus, text)


def deserialize_query(el: Element) -> IntegrationStatus:
    return from_query_text(el.text or "")
