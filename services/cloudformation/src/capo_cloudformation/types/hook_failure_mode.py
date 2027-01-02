"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookFailureMode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookFailureMode: TypeAlias = Literal[
    "FAIL",
    "WARN",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> HookFailureMode:
    return cast(HookFailureMode, text)


def _deserialize_query(el: Element) -> HookFailureMode:
    return _from_query_text(el.text or "")
