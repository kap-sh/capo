"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CreateCampaignRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.campaign_name
    import capo_connectcampaignsv2.types.channel_subtype_config
    import capo_connectcampaignsv2.types.communication_limits_config
    import capo_connectcampaignsv2.types.communication_time_config
    import capo_connectcampaignsv2.types.entry_limits_config
    import capo_connectcampaignsv2.types.external_campaign_type
    import capo_connectcampaignsv2.types.instance_id
    import capo_connectcampaignsv2.types.schedule
    import capo_connectcampaignsv2.types.source
    import capo_connectcampaignsv2.types.tag_map


class CreateCampaignRequest(TypedDict, closed=True):
    name: "capo_connectcampaignsv2.types.campaign_name.CampaignName"
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    channel_subtype_config: NotRequired[
        "capo_connectcampaignsv2.types.channel_subtype_config.ChannelSubtypeConfig"
    ]
    type: NotRequired[
        "capo_connectcampaignsv2.types.external_campaign_type.ExternalCampaignType"
    ]
    source: NotRequired["capo_connectcampaignsv2.types.source.Source"]
    connect_campaign_flow_arn: NotRequired["capo_connectcampaignsv2.types.arn.Arn"]
    schedule: NotRequired["capo_connectcampaignsv2.types.schedule.Schedule"]
    entry_limits_config: NotRequired[
        "capo_connectcampaignsv2.types.entry_limits_config.EntryLimitsConfig"
    ]
    communication_time_config: NotRequired[
        "capo_connectcampaignsv2.types.communication_time_config.CommunicationTimeConfig"
    ]
    communication_limits_override: NotRequired[
        "capo_connectcampaignsv2.types.communication_limits_config.CommunicationLimitsConfig"
    ]
    tags: NotRequired["capo_connectcampaignsv2.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCampaignRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["connectInstanceId"] = value["connect_instance_id"]
    if "channel_subtype_config" in value:
        import capo_connectcampaignsv2.types.channel_subtype_config

        out["channelSubtypeConfig"] = (
            capo_connectcampaignsv2.types.channel_subtype_config._serialize_json(
                value["channel_subtype_config"]
            )
        )
    if "type" in value:
        out["type"] = value["type"]
    if "source" in value:
        import capo_connectcampaignsv2.types.source

        out["source"] = capo_connectcampaignsv2.types.source._serialize_json(
            value["source"]
        )
    if "connect_campaign_flow_arn" in value:
        out["connectCampaignFlowArn"] = value["connect_campaign_flow_arn"]
    if "schedule" in value:
        import capo_connectcampaignsv2.types.schedule

        out["schedule"] = capo_connectcampaignsv2.types.schedule._serialize_json(
            value["schedule"]
        )
    if "entry_limits_config" in value:
        import capo_connectcampaignsv2.types.entry_limits_config

        out["entryLimitsConfig"] = (
            capo_connectcampaignsv2.types.entry_limits_config._serialize_json(
                value["entry_limits_config"]
            )
        )
    if "communication_time_config" in value:
        import capo_connectcampaignsv2.types.communication_time_config

        out["communicationTimeConfig"] = (
            capo_connectcampaignsv2.types.communication_time_config._serialize_json(
                value["communication_time_config"]
            )
        )
    if "communication_limits_override" in value:
        import capo_connectcampaignsv2.types.communication_limits_config

        out["communicationLimitsOverride"] = (
            capo_connectcampaignsv2.types.communication_limits_config._serialize_json(
                value["communication_limits_override"]
            )
        )
    if "tags" in value:
        import capo_connectcampaignsv2.types.tag_map

        out["tags"] = capo_connectcampaignsv2.types.tag_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateCampaignRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_subtype_config" in value:
        import capo_connectcampaignsv2.types.channel_subtype_config

        out["channel_subtype_config"] = (
            capo_connectcampaignsv2.types.channel_subtype_config._redact_sensitive(
                value["channel_subtype_config"]
            )
        )
    return out
