"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DisassociateUserAccessLoggingSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DisassociateUserAccessLoggingSettingsRequest(TypedDict, closed=True):
    portal_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the web portal.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateUserAccessLoggingSettingsRequest) -> dict:
    out: dict = {}
    return out
