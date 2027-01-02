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
def _from_query_text(text: str) -> HookTargetAction:
    return cast(HookTargetAction, text)


def _deserialize_query(el: Element) -> HookTargetAction:
    return _from_query_text(el.text or "")
