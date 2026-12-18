"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetCampaignVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetCampaignVersionRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    campaign_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the campaign.</p>"""
    version: "capo_pinpoint.types.__string.__string"
    """<p>The unique version number (Version property) for the campaign version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCampaignVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCampaignVersionRequest:
    out: GetCampaignVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("CampaignId") is not None:
        out["campaign_id"] = data["CampaignId"]
    else:
        out["campaign_id"] = ""
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = ""
    return out
