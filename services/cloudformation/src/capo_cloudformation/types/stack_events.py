"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackEvents``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_event

StackEvents: TypeAlias = list["capo_cloudformation.types.stack_event.StackEvent"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackEvents:
    import capo_cloudformation.types.stack_event

    out: StackEvents = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.stack_event._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackEvents:
    import capo_cloudformation.types.stack_event

    out: StackEvents = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.stack_event._deserialize_query(child))
    return out
