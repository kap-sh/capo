"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_summary

StackSummaries: TypeAlias = list["capo_cloudformation.types.stack_summary.StackSummary"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> StackSummaries:
    import capo_cloudformation.types.stack_summary

    out: StackSummaries = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.stack_summary.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> StackSummaries:
    import capo_cloudformation.types.stack_summary

    out: StackSummaries = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.stack_summary.deserialize_query(child))
    return out
