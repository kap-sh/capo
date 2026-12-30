"""Generated from Smithy shape ``com.amazonaws.rds#LocalWriteForwardingStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

LocalWriteForwardingStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabling",
    "disabling",
    "requested",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> LocalWriteForwardingStatus:
    return cast(LocalWriteForwardingStatus, text)


def deserialize_query(el: Element) -> LocalWriteForwardingStatus:
    return from_query_text(el.text or "")
