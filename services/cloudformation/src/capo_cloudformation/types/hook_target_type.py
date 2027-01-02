"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookTargetType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookTargetType: TypeAlias = Literal["RESOURCE",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> HookTargetType:
    return cast(HookTargetType, text)


def _deserialize_query(el: Element) -> HookTargetType:
    return _from_query_text(el.text or "")
