"""Generated from Smithy shape ``com.amazonaws.cloudformation#GeneratedTemplateResourceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

GeneratedTemplateResourceStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "FAILED",
    "COMPLETE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> GeneratedTemplateResourceStatus:
    return cast(GeneratedTemplateResourceStatus, text)


def _deserialize_query(el: Element) -> GeneratedTemplateResourceStatus:
    return _from_query_text(el.text or "")
