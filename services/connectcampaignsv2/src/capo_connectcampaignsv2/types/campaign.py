"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#Campaign``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.campaign_arn
    import capo_connectcampaignsv2.types.campaign_id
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
    import capo_connectcampaignsv2.types.time_stamp


class Campaign(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    arn: "capo_connectcampaignsv2.types.campaign_arn.CampaignArn"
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
    last_modified_time: NotRequired[
        "capo_connectcampaignsv2.types.time_stamp.TimeStamp"
    ]
    """The timestamp of the most recent modification to the campaign or its configuration. Null for campaigns created before this field was introduced."""
    tags: NotRequired["capo_connectcampaignsv2.types.tag_map.TagMap"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Campaign:
    out: Campaign = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("connectInstanceId") is not None:
        out["connect_instance_id"] = data["connectInstanceId"]
    else:
        out["connect_instance_id"] = ""
    if data.get("channelSubtypeConfig") is not None:
        import capo_connectcampaignsv2.types.channel_subtype_config

        out["channel_subtype_config"] = (
            capo_connectcampaignsv2.types.channel_subtype_config._deserialize_json(
                data["channelSubtypeConfig"]
            )
        )
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("source") is not None:
        import capo_connectcampaignsv2.types.source

        out["source"] = capo_connectcampaignsv2.types.source._deserialize_json(
            data["source"]
        )
    if data.get("connectCampaignFlowArn") is not None:
        out["connect_campaign_flow_arn"] = data["connectCampaignFlowArn"]
    if data.get("schedule") is not None:
        import capo_connectcampaignsv2.types.schedule

        out["schedule"] = capo_connectcampaignsv2.types.schedule._deserialize_json(
            data["schedule"]
        )
    if data.get("entryLimitsConfig") is not None:
        import capo_connectcampaignsv2.types.entry_limits_config

        out["entry_limits_config"] = (
            capo_connectcampaignsv2.types.entry_limits_config._deserialize_json(
                data["entryLimitsConfig"]
            )
        )
    if data.get("communicationTimeConfig") is not None:
        import capo_connectcampaignsv2.types.communication_time_config

        out["communication_time_config"] = (
            capo_connectcampaignsv2.types.communication_time_config._deserialize_json(
                data["communicationTimeConfig"]
            )
        )
    if data.get("communicationLimitsOverride") is not None:
        import capo_connectcampaignsv2.types.communication_limits_config

        out["communication_limits_override"] = (
            capo_connectcampaignsv2.types.communication_limits_config._deserialize_json(
                data["communicationLimitsOverride"]
            )
        )
    if data.get("lastModifiedTime") is not None:
        import capo_connectcampaignsv2.types.time_stamp

        out["last_modified_time"] = (
            capo_connectcampaignsv2.types.time_stamp._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    if data.get("tags") is not None:
        import capo_connectcampaignsv2.types.tag_map

        out["tags"] = capo_connectcampaignsv2.types.tag_map._deserialize_json(
            data["tags"]
        )
    return out


def _redact_sensitive(value: Campaign) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_subtype_config" in value:
        import capo_connectcampaignsv2.types.channel_subtype_config

        out["channel_subtype_config"] = (
            capo_connectcampaignsv2.types.channel_subtype_config._redact_sensitive(
                value["channel_subtype_config"]
            )
        )
    return out
