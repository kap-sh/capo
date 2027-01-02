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
def _from_query_text(text: str) -> WarningType:
    return cast(WarningType, text)


def _deserialize_query(el: Element) -> WarningType:
    return _from_query_text(el.text or "")
