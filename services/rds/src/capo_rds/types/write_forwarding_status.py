"""Generated from Smithy shape ``com.amazonaws.rds#WriteForwardingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

WriteForwardingStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabling",
    "disabling",
    "unknown",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> WriteForwardingStatus:
    return cast(WriteForwardingStatus, text)


def deserialize_query(el: Element) -> WriteForwardingStatus:
    return from_query_text(el.text or "")
