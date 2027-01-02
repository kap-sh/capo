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
def _from_query_text(text: str) -> LocalWriteForwardingStatus:
    return cast(LocalWriteForwardingStatus, text)


def _deserialize_query(el: Element) -> LocalWriteForwardingStatus:
    return _from_query_text(el.text or "")
