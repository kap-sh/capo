"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetOperationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_set_operation_summary

StackSetOperationSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_set_operation_summary.StackSetOperationSummary"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> StackSetOperationSummaries:
    import capo_cloudformation.types.stack_set_operation_summary

    out: StackSetOperationSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_set_operation_summary.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> StackSetOperationSummaries:
    import capo_cloudformation.types.stack_set_operation_summary

    out: StackSetOperationSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_set_operation_summary.deserialize_query(
                child
            )
        )
    return out
