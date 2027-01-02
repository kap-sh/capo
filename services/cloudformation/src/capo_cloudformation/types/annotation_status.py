"""Generated from Smithy shape ``com.amazonaws.cloudformation#AnnotationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AnnotationStatus: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AnnotationStatus:
    return cast(AnnotationStatus, text)


def _deserialize_query(el: Element) -> AnnotationStatus:
    return _from_query_text(el.text or "")
