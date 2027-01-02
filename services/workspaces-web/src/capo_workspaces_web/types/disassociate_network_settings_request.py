"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DisassociateNetworkSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DisassociateNetworkSettingsRequest(TypedDict, closed=True):
    portal_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the web portal.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateNetworkSettingsRequest) -> dict:
    out: dict = {}
    return out
