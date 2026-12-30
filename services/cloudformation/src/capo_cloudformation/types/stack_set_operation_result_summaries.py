"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetOperationResultSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_set_operation_result_summary

StackSetOperationResultSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_set_operation_result_summary.StackSetOperationResultSummary"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> StackSetOperationResultSummaries:
    import capo_cloudformation.types.stack_set_operation_result_summary

    out: StackSetOperationResultSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_set_operation_result_summary.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> StackSetOperationResultSummaries:
    import capo_cloudformation.types.stack_set_operation_result_summary

    out: StackSetOperationResultSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_set_operation_result_summary.deserialize_query(
                child
            )
        )
    return out
