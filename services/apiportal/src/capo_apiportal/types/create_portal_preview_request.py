"""Generated from Smithy shape ``com.amazonaws.apiportal#CreatePortalPreviewRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.portal_id


class CreatePortalPreviewRequest(TypedDict, closed=True):
    portal_id: "capo_apiportal.types.portal_id.PortalId"
    """The identifier of the portal."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePortalPreviewRequest) -> dict:
    out: dict = {}
    return out
