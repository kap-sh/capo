"""Generated from Smithy shape ``com.amazonaws.qbusiness#AppliedAttachmentsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.attachments_control_mode


class AppliedAttachmentsConfiguration(TypedDict, closed=True):
    attachments_control_mode: NotRequired[
        "capo_qbusiness.types.attachments_control_mode.AttachmentsControlMode"
    ]
    """<p>Information about whether file upload during chat functionality is activated for your application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppliedAttachmentsConfiguration:
    out: AppliedAttachmentsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("attachmentsControlMode") is not None:
        import capo_qbusiness.types.attachments_control_mode

        out["attachments_control_mode"] = (
            capo_qbusiness.types.attachments_control_mode._deserialize_json(
                data["attachmentsControlMode"]
            )
        )
    return out
