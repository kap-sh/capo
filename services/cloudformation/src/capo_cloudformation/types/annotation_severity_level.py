"""Generated from Smithy shape ``com.amazonaws.cloudformation#AnnotationSeverityLevel``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AnnotationSeverityLevel: TypeAlias = Literal[
    "INFORMATIONAL",
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AnnotationSeverityLevel:
    return cast(AnnotationSeverityLevel, text)


def _deserialize_query(el: Element) -> AnnotationSeverityLevel:
    return _from_query_text(el.text or "")
