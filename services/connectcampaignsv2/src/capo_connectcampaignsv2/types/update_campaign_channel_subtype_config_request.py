"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#UpdateCampaignChannelSubtypeConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.channel_subtype_config


class UpdateCampaignChannelSubtypeConfigRequest(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    channel_subtype_config: (
        "capo_connectcampaignsv2.types.channel_subtype_config.ChannelSubtypeConfig"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCampaignChannelSubtypeConfigRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.channel_subtype_config

    out["channelSubtypeConfig"] = (
        capo_connectcampaignsv2.types.channel_subtype_config._serialize_json(
            value["channel_subtype_config"]
        )
    )
    return out


def _redact_sensitive(
    value: UpdateCampaignChannelSubtypeConfigRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_subtype_config" in value:
        import capo_connectcampaignsv2.types.channel_subtype_config

        out["channel_subtype_config"] = (
            capo_connectcampaignsv2.types.channel_subtype_config._redact_sensitive(
                value["channel_subtype_config"]
            )
        )
    return out
