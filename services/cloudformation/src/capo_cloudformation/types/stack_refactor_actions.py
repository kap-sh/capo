"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorActions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_refactor_action

StackRefactorActions: TypeAlias = list[
    "capo_cloudformation.types.stack_refactor_action.StackRefactorAction"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> StackRefactorActions:
    import capo_cloudformation.types.stack_refactor_action

    out: StackRefactorActions = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.stack_refactor_action.deserialize_query(child)
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> StackRefactorActions:
    import capo_cloudformation.types.stack_refactor_action

    out: StackRefactorActions = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.stack_refactor_action.deserialize_query(child)
        )
    return out
