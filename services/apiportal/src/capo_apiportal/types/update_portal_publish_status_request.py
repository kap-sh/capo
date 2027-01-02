"""Generated from Smithy shape ``com.amazonaws.apiportal#UpdatePortalPublishStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.desired_publish_status
    import capo_apiportal.types.portal_id
    import capo_apiportal.types.publish_description


class UpdatePortalPublishStatusRequest(TypedDict, closed=True):
    portal_id: "capo_apiportal.types.portal_id.PortalId"
    """The identifier of the portal."""
    status: "capo_apiportal.types.desired_publish_status.DesiredPublishStatus"
    description: NotRequired[
        "capo_apiportal.types.publish_description.PublishDescription"
    ]
    """A description of this publish request, up to 1024 characters."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePortalPublishStatusRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.desired_publish_status

    out["status"] = capo_apiportal.types.desired_publish_status._serialize_json(
        value["status"]
    )
    if "description" in value:
        out["description"] = value["description"]
    return out
