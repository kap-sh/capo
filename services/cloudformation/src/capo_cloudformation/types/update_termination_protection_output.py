"""Generated from Smithy shape ``com.amazonaws.cloudformation#UpdateTerminationProtectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_id


class UpdateTerminationProtectionOutput(TypedDict, closed=True):
    stack_id: NotRequired["capo_cloudformation.types.stack_id.StackId"]
    """<p>The unique ID of the stack.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UpdateTerminationProtectionOutput:
    out: UpdateTerminationProtectionOutput = {}  # type: ignore[typeddict-item]
    child_stack_id = el.find("StackId")
    if child_stack_id is not None:
        out["stack_id"] = str(child_stack_id.text or "")
    return out
