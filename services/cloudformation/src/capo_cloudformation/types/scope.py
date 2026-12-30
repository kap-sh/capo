"""Generated from Smithy shape ``com.amazonaws.cloudformation#Scope``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_attribute

Scope: TypeAlias = list[
    "capo_cloudformation.types.resource_attribute.ResourceAttribute"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> Scope:
    import capo_cloudformation.types.resource_attribute

    out: Scope = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.resource_attribute.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> Scope:
    import capo_cloudformation.types.resource_attribute

    out: Scope = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.resource_attribute.deserialize_query(child)
        )
    return out
