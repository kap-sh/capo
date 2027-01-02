"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DisassociateSessionLoggerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DisassociateSessionLoggerRequest(TypedDict, closed=True):
    portal_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the portal to disassociate from the a session logger.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateSessionLoggerRequest) -> dict:
    out: dict = {}
    return out
