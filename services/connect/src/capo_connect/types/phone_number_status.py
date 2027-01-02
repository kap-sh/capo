"""Generated from Smithy shape ``com.amazonaws.connect#PhoneNumberStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.phone_number_workflow_message
    import capo_connect.types.phone_number_workflow_status


class PhoneNumberStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_connect.types.phone_number_workflow_status.PhoneNumberWorkflowStatus"
    ]
    """<p>The status.</p>"""
    message: NotRequired[
        "capo_connect.types.phone_number_workflow_message.PhoneNumberWorkflowMessage"
    ]
    """<p>The status message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberStatus:
    out: PhoneNumberStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_connect.types.phone_number_workflow_status

        out["status"] = (
            capo_connect.types.phone_number_workflow_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
