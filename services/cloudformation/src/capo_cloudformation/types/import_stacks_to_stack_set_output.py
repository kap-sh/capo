"""Generated from Smithy shape ``com.amazonaws.cloudformation#ImportStacksToStackSetOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.client_request_token


class ImportStacksToStackSetOutput(TypedDict, closed=True):
    operation_id: NotRequired[
        "capo_cloudformation.types.client_request_token.ClientRequestToken"
    ]
    """<p>The unique identifier for the StackSet operation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ImportStacksToStackSetOutput:
    out: ImportStacksToStackSetOutput = {}  # type: ignore[typeddict-item]
    child_operation_id = el.find("OperationId")
    if child_operation_id is not None:
        out["operation_id"] = str(child_operation_id.text or "")
    return out
