"""Generated from Smithy shape ``com.amazonaws.cloudformation#PolicyAction``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

PolicyAction: TypeAlias = Literal[
    "Delete",
    "Retain",
    "Snapshot",
    "ReplaceAndDelete",
    "ReplaceAndRetain",
    "ReplaceAndSnapshot",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> PolicyAction:
    return cast(PolicyAction, text)


def deserialize_query(el: Element) -> PolicyAction:
    return from_query_text(el.text or "")
