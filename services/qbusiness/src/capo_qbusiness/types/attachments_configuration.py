"""Generated from Smithy shape ``com.amazonaws.qbusiness#AttachmentsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.attachments_control_mode


class AttachmentsConfiguration(TypedDict, closed=True):
    attachments_control_mode: (
        "capo_qbusiness.types.attachments_control_mode.AttachmentsControlMode"
    )
    """<p>Status information about whether file upload functionality is activated or deactivated for your end user.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AttachmentsConfiguration) -> dict:
    out: dict = {}
    import capo_qbusiness.types.attachments_control_mode

    out["attachmentsControlMode"] = (
        capo_qbusiness.types.attachments_control_mode._serialize_json(
            value["attachments_control_mode"]
        )
    )
    return out
