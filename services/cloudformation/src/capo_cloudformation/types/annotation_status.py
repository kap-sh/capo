"""Generated from Smithy shape ``com.amazonaws.cloudformation#AnnotationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AnnotationStatus: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AnnotationStatus:
    return cast(AnnotationStatus, text)


def deserialize_query(el: Element) -> AnnotationStatus:
    return from_query_text(el.text or "")
