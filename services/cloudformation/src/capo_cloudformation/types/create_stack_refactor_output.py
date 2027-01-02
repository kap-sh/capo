"""Generated from Smithy shape ``com.amazonaws.cloudformation#CreateStackRefactorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_refactor_id


class CreateStackRefactorOutput(TypedDict, closed=True):
    stack_refactor_id: NotRequired[
        "capo_cloudformation.types.stack_refactor_id.StackRefactorId"
    ]
    """<p>The ID associated with the stack refactor created from the <a>CreateStackRefactor</a> action.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateStackRefactorOutput:
    out: CreateStackRefactorOutput = {}  # type: ignore[typeddict-item]
    child_stack_refactor_id = el.find("StackRefactorId")
    if child_stack_refactor_id is not None:
        out["stack_refactor_id"] = str(child_stack_refactor_id.text or "")
    return out
