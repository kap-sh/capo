"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorTagResources``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.tag

StackRefactorTagResources: TypeAlias = list["capo_cloudformation.types.tag.Tag"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackRefactorTagResources:
    import capo_cloudformation.types.tag

    out: StackRefactorTagResources = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.tag._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackRefactorTagResources:
    import capo_cloudformation.types.tag

    out: StackRefactorTagResources = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.tag._deserialize_query(child))
    return out
