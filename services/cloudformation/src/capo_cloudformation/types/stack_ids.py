"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackIds``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_id

StackIds: TypeAlias = list["capo_cloudformation.types.stack_id.StackId"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackIds:
    out: StackIds = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackIds:
    out: StackIds = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
