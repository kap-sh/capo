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
def _from_query_text(text: str) -> PolicyAction:
    return cast(PolicyAction, text)


def _deserialize_query(el: Element) -> PolicyAction:
    return _from_query_text(el.text or "")
