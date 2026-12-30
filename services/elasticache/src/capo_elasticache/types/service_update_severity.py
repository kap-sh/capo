"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateSeverity``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ServiceUpdateSeverity: TypeAlias = Literal[
    "critical",
    "important",
    "medium",
    "low",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ServiceUpdateSeverity:
    return cast(ServiceUpdateSeverity, text)


def deserialize_query(el: Element) -> ServiceUpdateSeverity:
    return from_query_text(el.text or "")
