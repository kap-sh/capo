"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_set


class DescribeStackSetOutput(TypedDict, closed=True):
    stack_set: NotRequired["capo_cloudformation.types.stack_set.StackSet"]
    """<p>The specified StackSet.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeStackSetOutput:
    out: DescribeStackSetOutput = {}  # type: ignore[typeddict-item]
    child_stack_set = el.find("StackSet")
    if child_stack_set is not None:
        import capo_cloudformation.types.stack_set

        out["stack_set"] = capo_cloudformation.types.stack_set._deserialize_query(
            child_stack_set
        )
    return out
