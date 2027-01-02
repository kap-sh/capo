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
def _from_query_text(text: str) -> WriteForwardingStatus:
    return cast(WriteForwardingStatus, text)


def _deserialize_query(el: Element) -> WriteForwardingStatus:
    return _from_query_text(el.text or "")
