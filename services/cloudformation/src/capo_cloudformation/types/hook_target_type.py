"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookTargetType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookTargetType: TypeAlias = Literal["RESOURCE",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> HookTargetType:
    return cast(HookTargetType, text)


def deserialize_query(el: Element) -> HookTargetType:
    return from_query_text(el.text or "")
