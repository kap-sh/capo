"""Generated from Smithy shape ``com.amazonaws.apiportal#GetPortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.portal_id


class GetPortalRequest(TypedDict, closed=True):
    portal_id: "capo_apiportal.types.portal_id.PortalId"
    """The identifier of the portal."""


# --- restJson1 ser/de ---
def serialize_json(value: GetPortalRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPortalRequest:
    out: GetPortalRequest = {}  # type: ignore[typeddict-item]
    if data.get("portalId") is not None:
        out["portal_id"] = data["portalId"]
    else:
        out["portal_id"] = ""
    return out
