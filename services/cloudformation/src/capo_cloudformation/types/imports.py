"""Generated from Smithy shape ``com.amazonaws.cloudformation#Imports``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_name

Imports: TypeAlias = list["capo_cloudformation.types.stack_name.StackName"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Imports:
    out: Imports = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Imports:
    out: Imports = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
