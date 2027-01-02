"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CampaignSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.campaign_arn
    import capo_connectcampaignsv2.types.campaign_id
    import capo_connectcampaignsv2.types.campaign_name
    import capo_connectcampaignsv2.types.channel_subtype_list
    import capo_connectcampaignsv2.types.entry_limits_config
    import capo_connectcampaignsv2.types.external_campaign_type
    import capo_connectcampaignsv2.types.instance_id
    import capo_connectcampaignsv2.types.schedule
    import capo_connectcampaignsv2.types.time_stamp


class CampaignSummary(TypedDict, closed=True):
    id: "capo_connectcampaignsv2.types.campaign_id.CampaignId"
    arn: "capo_connectcampaignsv2.types.campaign_arn.CampaignArn"
    name: "capo_connectcampaignsv2.types.campaign_name.CampaignName"
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    channel_subtypes: (
        "capo_connectcampaignsv2.types.channel_subtype_list.ChannelSubtypeList"
    )
    type: NotRequired[
        "capo_connectcampaignsv2.types.external_campaign_type.ExternalCampaignType"
    ]
    schedule: NotRequired["capo_connectcampaignsv2.types.schedule.Schedule"]
    entry_limits_config: NotRequired[
        "capo_connectcampaignsv2.types.entry_limits_config.EntryLimitsConfig"
    ]
    connect_campaign_flow_arn: NotRequired["capo_connectcampaignsv2.types.arn.Arn"]
    last_modified_time: NotRequired[
        "capo_connectcampaignsv2.types.time_stamp.TimeStamp"
    ]
    """The timestamp of the most recent modification to the campaign or its configuration. Null for campaigns created before this field was introduced."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CampaignSummary:
    out: CampaignSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("channelSubtypes") is not None:
        import capo_connectcampaignsv2.types.channel_subtype_list

        out["channel_subtypes"] = (
            capo_connectcampaignsv2.types.channel_subtype_list._deserialize_json(
                data["channelSubtypes"]
            )
        )
    else:
        out["channel_subtypes"] = []
    if data.get("type") is not None:
        out["type"] = data["type"]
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
    if data.get("connectCampaignFlowArn") is not None:
        out["connect_campaign_flow_arn"] = data["connectCampaignFlowArn"]
    if data.get("lastModifiedTime") is not None:
        import capo_connectcampaignsv2.types.time_stamp

        out["last_modified_time"] = (
            capo_connectcampaignsv2.types.time_stamp._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    return out
