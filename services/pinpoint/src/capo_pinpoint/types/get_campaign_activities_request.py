"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetCampaignActivitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class GetCampaignActivitiesRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    campaign_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the campaign.</p>"""
    page_size: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The maximum number of items to include in each page of a paginated response. This parameter is not supported for application, campaign, and journey metrics.</p>"""
    token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The NextToken string that specifies which page of results to return in a paginated response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCampaignActivitiesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCampaignActivitiesRequest:
    out: GetCampaignActivitiesRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("CampaignId") is not None:
        out["campaign_id"] = data["CampaignId"]
    else:
        out["campaign_id"] = ""
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    if data.get("Token") is not None:
        out["token"] = data["Token"]
    return out
