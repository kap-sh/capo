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
def _from_query_text(text: str) -> EventType:
    return cast(EventType, text)


def _deserialize_query(el: Element) -> EventType:
    return _from_query_text(el.text or "")
