"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_resources


class DescribeStackResourcesOutput(TypedDict, closed=True):
    stack_resources: NotRequired[
        "capo_cloudformation.types.stack_resources.StackResources"
    ]
    """<p>A list of <code>StackResource</code> structures.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeStackResourcesOutput:
    out: DescribeStackResourcesOutput = {}  # type: ignore[typeddict-item]
    child_stack_resources = el.find("StackResources")
    if child_stack_resources is not None:
        import capo_cloudformation.types.stack_resources

        out["stack_resources"] = (
            capo_cloudformation.types.stack_resources._deserialize_query(
                child_stack_resources
            )
        )
    return out
