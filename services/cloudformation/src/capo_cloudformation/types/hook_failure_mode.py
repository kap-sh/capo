"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookFailureMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookFailureMode: TypeAlias = Literal[
    "FAIL",
    "WARN",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> HookFailureMode:
    return cast(HookFailureMode, text)


def deserialize_query(el: Element) -> HookFailureMode:
    return from_query_text(el.text or "")
