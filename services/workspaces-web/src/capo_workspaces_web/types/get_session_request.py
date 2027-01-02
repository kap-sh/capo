"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.portal_id
    import capo_workspaces_web.types.session_id


class GetSessionRequest(TypedDict, closed=True):
    portal_id: "capo_workspaces_web.types.portal_id.PortalId"
    """<p>The ID of the web portal for the session.</p>"""
    session_id: "capo_workspaces_web.types.session_id.SessionId"
    """<p>The ID of the session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSessionRequest) -> dict:
    out: dict = {}
    return out
