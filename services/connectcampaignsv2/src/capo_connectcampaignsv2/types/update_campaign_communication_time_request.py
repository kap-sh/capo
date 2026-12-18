"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignCommunicationTimeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.communication_time_config


class UpdateCampaignCommunicationTimeRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    communication_time_config: "capo_connectcampaignsv2.types.communication_time_config.CommunicationTimeConfig"


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCampaignCommunicationTimeRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.communication_time_config

    out["communicationTimeConfig"] = (
        capo_connectcampaignsv2.types.communication_time_config.serialize_json(
            value["communication_time_config"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateCampaignCommunicationTimeRequest:
    out: UpdateCampaignCommunicationTimeRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("communicationTimeConfig") is not None:
        import capo_connectcampaignsv2.types.communication_time_config

        out["communication_time_config"] = (
            capo_connectcampaignsv2.types.communication_time_config.deserialize_json(
                data["communicationTimeConfig"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateCampaignCommunicationTimeRequest.communication_time_config required"
        )
    return out
