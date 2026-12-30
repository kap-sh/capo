"""Generated from Smithy shape ``com.amazonaws.cloudformation#WarningType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

WarningType: TypeAlias = Literal[
    "MUTUALLY_EXCLUSIVE_PROPERTIES",
    "UNSUPPORTED_PROPERTIES",
    "MUTUALLY_EXCLUSIVE_TYPES",
    "EXCLUDED_PROPERTIES",
    "EXCLUDED_RESOURCES",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> WarningType:
    return cast(WarningType, text)


def deserialize_query(el: Element) -> WarningType:
    return from_query_text(el.text or "")
