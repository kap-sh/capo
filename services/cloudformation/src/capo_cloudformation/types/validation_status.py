"""Generated from Smithy shape ``com.amazonaws.cloudformation#ValidationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ValidationStatus: TypeAlias = Literal[
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ValidationStatus:
    return cast(ValidationStatus, text)


def deserialize_query(el: Element) -> ValidationStatus:
    return from_query_text(el.text or "")
