"""Generated from Smithy shape ``com.amazonaws.cloudformation#Stacks``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack

Stacks: TypeAlias = list["capo_cloudformation.types.stack.Stack"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> Stacks:
    import capo_cloudformation.types.stack

    out: Stacks = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.stack.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> Stacks:
    import capo_cloudformation.types.stack

    out: Stacks = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.stack.deserialize_query(child))
    return out
