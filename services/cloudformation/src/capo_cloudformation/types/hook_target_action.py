"""Generated from Smithy shape ``com.amazonaws.cloudformation#HookTargetAction``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

HookTargetAction: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "DELETE",
    "IMPORT",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> HookTargetAction:
    return cast(HookTargetAction, text)


def deserialize_query(el: Element) -> HookTargetAction:
    return from_query_text(el.text or "")
