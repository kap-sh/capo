"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateCampaignRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.write_campaign_request


class UpdateCampaignRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    campaign_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the campaign.</p>"""
    write_campaign_request: NotRequired[
        "capo_pinpoint.types.write_campaign_request.WriteCampaignRequest"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCampaignRequest) -> dict:
    out: dict = {}
    if "write_campaign_request" in value:
        import capo_pinpoint.types.write_campaign_request

        out["WriteCampaignRequest"] = (
            capo_pinpoint.types.write_campaign_request.serialize_json(
                value["write_campaign_request"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateCampaignRequest:
    out: UpdateCampaignRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("CampaignId") is not None:
        out["campaign_id"] = data["CampaignId"]
    else:
        out["campaign_id"] = ""
    if data.get("WriteCampaignRequest") is not None:
        import capo_pinpoint.types.write_campaign_request

        out["write_campaign_request"] = (
            capo_pinpoint.types.write_campaign_request.deserialize_json(
                data["WriteCampaignRequest"]
            )
        )
    return out
