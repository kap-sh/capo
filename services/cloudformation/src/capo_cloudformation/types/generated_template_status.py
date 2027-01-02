"""Generated from Smithy shape ``com.amazonaws.cloudformation#GeneratedTemplateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

GeneratedTemplateStatus: TypeAlias = Literal[
    "CREATE_PENDING",
    "UPDATE_PENDING",
    "DELETE_PENDING",
    "CREATE_IN_PROGRESS",
    "UPDATE_IN_PROGRESS",
    "DELETE_IN_PROGRESS",
    "FAILED",
    "COMPLETE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> GeneratedTemplateStatus:
    return cast(GeneratedTemplateStatus, text)


def _deserialize_query(el: Element) -> GeneratedTemplateStatus:
    return _from_query_text(el.text or "")
