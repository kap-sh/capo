"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_instance_summary

StackInstanceSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_instance_summary.StackInstanceSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackInstanceSummaries:
    import capo_cloudformation.types.stack_instance_summary

    out: StackInstanceSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_instance_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackInstanceSummaries:
    import capo_cloudformation.types.stack_instance_summary

    out: StackInstanceSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_instance_summary._deserialize_query(child)
        )
    return out
