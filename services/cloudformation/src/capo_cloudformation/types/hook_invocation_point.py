"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookInvocationPoint``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookInvocationPoint: TypeAlias = Literal["PRE_PROVISION",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> HookInvocationPoint:
    return cast(HookInvocationPoint, text)


def _deserialize_query(el: Element) -> HookInvocationPoint:
    return _from_query_text(el.text or "")
