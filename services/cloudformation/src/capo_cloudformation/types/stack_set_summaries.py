"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_set_summary

StackSetSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_set_summary.StackSetSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackSetSummaries:
    import capo_cloudformation.types.stack_set_summary

    out: StackSetSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_set_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackSetSummaries:
    import capo_cloudformation.types.stack_set_summary

    out: StackSetSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_set_summary._deserialize_query(child)
        )
    return out
