"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackResourceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_resource_summary

StackResourceSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_resource_summary.StackResourceSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackResourceSummaries:
    import capo_cloudformation.types.stack_resource_summary

    out: StackResourceSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_resource_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackResourceSummaries:
    import capo_cloudformation.types.stack_resource_summary

    out: StackResourceSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_resource_summary._deserialize_query(child)
        )
    return out
