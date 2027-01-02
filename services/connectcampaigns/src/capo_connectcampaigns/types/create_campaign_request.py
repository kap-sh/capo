"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#CreateCampaignRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_name
    import capo_connectcampaigns.types.dialer_config
    import capo_connectcampaigns.types.instance_id
    import capo_connectcampaigns.types.outbound_call_config
    import capo_connectcampaigns.types.tag_map


class CreateCampaignRequest(TypedDict, closed=True):
    name: "capo_connectcampaigns.types.campaign_name.CampaignName"
    connect_instance_id: "capo_connectcampaigns.types.instance_id.InstanceId"
    dialer_config: "capo_connectcampaigns.types.dialer_config.DialerConfig"
    outbound_call_config: (
        "capo_connectcampaigns.types.outbound_call_config.OutboundCallConfig"
    )
    tags: NotRequired["capo_connectcampaigns.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCampaignRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["connectInstanceId"] = value["connect_instance_id"]
    import capo_connectcampaigns.types.dialer_config

    out["dialerConfig"] = capo_connectcampaigns.types.dialer_config._serialize_json(
        value["dialer_config"]
    )
    import capo_connectcampaigns.types.outbound_call_config

    out["outboundCallConfig"] = (
        capo_connectcampaigns.types.outbound_call_config._serialize_json(
            value["outbound_call_config"]
        )
    )
    if "tags" in value:
        import capo_connectcampaigns.types.tag_map

        out["tags"] = capo_connectcampaigns.types.tag_map._serialize_json(value["tags"])
    return out
