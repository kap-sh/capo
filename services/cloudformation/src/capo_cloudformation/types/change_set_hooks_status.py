"""Generated from Smithy shape ``com.amazonaws.cloudformation#ChangeSetHooksStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ChangeSetHooksStatus: TypeAlias = Literal[
    "PLANNING",
    "PLANNED",
    "UNAVAILABLE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ChangeSetHooksStatus:
    return cast(ChangeSetHooksStatus, text)


def deserialize_query(el: Element) -> ChangeSetHooksStatus:
    return from_query_text(el.text or "")
