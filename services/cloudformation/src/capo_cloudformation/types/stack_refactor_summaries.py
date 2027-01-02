"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_refactor_summary

StackRefactorSummaries: TypeAlias = list[
    "capo_cloudformation.types.stack_refactor_summary.StackRefactorSummary"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> StackRefactorSummaries:
    import capo_cloudformation.types.stack_refactor_summary

    out: StackRefactorSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_refactor_summary._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> StackRefactorSummaries:
    import capo_cloudformation.types.stack_refactor_summary

    out: StackRefactorSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_refactor_summary._deserialize_query(child)
        )
    return out
