"""Generated from Smithy shape ``com.amazonaws.cloudformation#ValidationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ValidationStatus: TypeAlias = Literal[
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ValidationStatus:
    return cast(ValidationStatus, text)


def _deserialize_query(el: Element) -> ValidationStatus:
    return _from_query_text(el.text or "")
