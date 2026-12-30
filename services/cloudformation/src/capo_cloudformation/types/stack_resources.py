"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackResources``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_resource

StackResources: TypeAlias = list[
    "capo_cloudformation.types.stack_resource.StackResource"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> StackResources:
    import capo_cloudformation.types.stack_resource

    out: StackResources = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.stack_resource.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> StackResources:
    import capo_cloudformation.types.stack_resource

    out: StackResources = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.stack_resource.deserialize_query(child))
    return out
