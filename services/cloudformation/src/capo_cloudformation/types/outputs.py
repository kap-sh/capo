"""Generated from Smithy shape ``com.amazonaws.cloudformation#Outputs``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.output

Outputs: TypeAlias = list["capo_cloudformation.types.output.Output"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> Outputs:
    import capo_cloudformation.types.output

    out: Outputs = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.output.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> Outputs:
    import capo_cloudformation.types.output

    out: Outputs = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.output.deserialize_query(child))
    return out
