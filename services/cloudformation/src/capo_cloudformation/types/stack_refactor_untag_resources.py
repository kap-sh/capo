"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorUntagResources``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.tag_key

StackRefactorUntagResources: TypeAlias = list[
    "capo_cloudformation.types.tag_key.TagKey"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackRefactorUntagResources:
    out: StackRefactorUntagResources = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackRefactorUntagResources:
    out: StackRefactorUntagResources = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
