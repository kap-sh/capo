"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookInvocationPoint``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookInvocationPoint: TypeAlias = Literal["PRE_PROVISION",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> HookInvocationPoint:
    return cast(HookInvocationPoint, text)


def deserialize_query(el: Element) -> HookInvocationPoint:
    return from_query_text(el.text or "")
