"""Generated from Smithy shape ``com.amazonaws.cloudformation#EventType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

EventType: TypeAlias = Literal[
    "STACK_EVENT",
    "PROGRESS_EVENT",
    "VALIDATION_ERROR",
    "PROVISIONING_ERROR",
    "HOOK_INVOCATION_ERROR",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> EventType:
    return cast(EventType, text)


def deserialize_query(el: Element) -> EventType:
    return from_query_text(el.text or "")
