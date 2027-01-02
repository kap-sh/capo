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
def _from_query_text(text: str) -> ResourceAttribute:
    return cast(ResourceAttribute, text)


def _deserialize_query(el: Element) -> ResourceAttribute:
    return _from_query_text(el.text or "")
