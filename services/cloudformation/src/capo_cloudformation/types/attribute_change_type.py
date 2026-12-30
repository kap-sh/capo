"""Generated from Smithy shape ``com.amazonaws.cloudformation#AttributeChangeType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AttributeChangeType: TypeAlias = Literal[
    "Add",
    "Remove",
    "Modify",
    "SyncWithActual",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AttributeChangeType:
    return cast(AttributeChangeType, text)


def deserialize_query(el: Element) -> AttributeChangeType:
    return from_query_text(el.text or "")
