"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourceAttribute``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ResourceAttribute: TypeAlias = Literal[
    "Properties",
    "Metadata",
    "CreationPolicy",
    "UpdatePolicy",
    "DeletionPolicy",
    "UpdateReplacePolicy",
    "Tags",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ResourceAttribute:
    return cast(ResourceAttribute, text)


def deserialize_query(el: Element) -> ResourceAttribute:
    return from_query_text(el.text or "")
