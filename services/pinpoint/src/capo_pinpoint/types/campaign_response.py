"""Generated from Smithy shape ``com.amazonaws.pinpoint#CampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.campaign_hook
    import capo_pinpoint.types.campaign_limits
    import capo_pinpoint.types.campaign_state
    import capo_pinpoint.types.custom_delivery_configuration
    import capo_pinpoint.types.list_of_treatment_resource
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.message_configuration
    import capo_pinpoint.types.schedule
    import capo_pinpoint.types.template_configuration


class CampaignResponse(TypedDict, closed=True):
    additional_treatments: NotRequired[
        "capo_pinpoint.types.list_of_treatment_resource.ListOfTreatmentResource"
    ]
    """<p>An array of responses, one for each treatment that you defined for the campaign, in addition to the default treatment.</p>"""
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application that the campaign applies to.</p>"""
    arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the campaign.</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the campaign was created.</p>"""
    custom_delivery_configuration: NotRequired[
        "capo_pinpoint.types.custom_delivery_configuration.CustomDeliveryConfiguration"
    ]
    """<p>The delivery configuration settings for sending the campaign through a custom channel.</p>"""
    default_state: NotRequired["capo_pinpoint.types.campaign_state.CampaignState"]
    """<p>The current status of the campaign's default treatment. This value exists only for campaigns that have more than one treatment.</p>"""
    description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the campaign.</p>"""
    holdout_percent: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The allocated percentage of users (segment members) who shouldn't receive messages from the campaign.</p>"""
    hook: NotRequired["capo_pinpoint.types.campaign_hook.CampaignHook"]
    """<p>The settings for the AWS Lambda function to use as a code hook for the campaign. You can use this hook to customize the segment that's used by the campaign.</p>"""
    id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the campaign.</p>"""
    is_paused: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the campaign is paused. A paused campaign doesn't run unless you resume it by changing this value to false.</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the campaign was last modified.</p>"""
    limits: NotRequired["capo_pinpoint.types.campaign_limits.CampaignLimits"]
    """<p>The messaging limits for the campaign.</p>"""
    message_configuration: NotRequired[
        "capo_pinpoint.types.message_configuration.MessageConfiguration"
    ]
    """<p>The message configuration settings for the campaign.</p>"""
    name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name of the campaign.</p>"""
    schedule: NotRequired["capo_pinpoint.types.schedule.Schedule"]
    """<p>The schedule settings for the campaign.</p>"""
    segment_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the segment that's associated with the campaign.</p>"""
    segment_version: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The version number of the segment that's associated with the campaign.</p>"""
    state: NotRequired["capo_pinpoint.types.campaign_state.CampaignState"]
    """<p>The current status of the campaign.</p>"""
    tags: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>A string-to-string map of key-value pairs that identifies the tags that are associated with the campaign. Each tag consists of a required tag key and an associated tag value.</p>"""
    template_configuration: NotRequired[
        "capo_pinpoint.types.template_configuration.TemplateConfiguration"
    ]
    """<p>The message template that’s used for the campaign.</p>"""
    treatment_description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the default treatment for the campaign.</p>"""
    treatment_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom name of the default treatment for the campaign, if the campaign has multiple treatments. A <i>treatment</i> is a variation of a campaign that's used for A/B testing.</p>"""
    version: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The version number of the campaign.</p>"""
    priority: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>Defines the priority of the campaign, used to decide the order of messages displayed to user if there are multiple messages scheduled to be displayed at the same moment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CampaignResponse:
    out: CampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdditionalTreatments") is not None:
        import capo_pinpoint.types.list_of_treatment_resource

        out["additional_treatments"] = (
            capo_pinpoint.types.list_of_treatment_resource._deserialize_json(
                data["AdditionalTreatments"]
            )
        )
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("CustomDeliveryConfiguration") is not None:
        import capo_pinpoint.types.custom_delivery_configuration

        out["custom_delivery_configuration"] = (
            capo_pinpoint.types.custom_delivery_configuration._deserialize_json(
                data["CustomDeliveryConfiguration"]
            )
        )
    if data.get("DefaultState") is not None:
        import capo_pinpoint.types.campaign_state

        out["default_state"] = capo_pinpoint.types.campaign_state._deserialize_json(
            data["DefaultState"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("HoldoutPercent") is not None:
        out["holdout_percent"] = data["HoldoutPercent"]
    if data.get("Hook") is not None:
        import capo_pinpoint.types.campaign_hook

        out["hook"] = capo_pinpoint.types.campaign_hook._deserialize_json(data["Hook"])
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("IsPaused") is not None:
        out["is_paused"] = data["IsPaused"]
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("Limits") is not None:
        import capo_pinpoint.types.campaign_limits

        out["limits"] = capo_pinpoint.types.campaign_limits._deserialize_json(
            data["Limits"]
        )
    if data.get("MessageConfiguration") is not None:
        import capo_pinpoint.types.message_configuration

        out["message_configuration"] = (
            capo_pinpoint.types.message_configuration._deserialize_json(
                data["MessageConfiguration"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Schedule") is not None:
        import capo_pinpoint.types.schedule

        out["schedule"] = capo_pinpoint.types.schedule._deserialize_json(
            data["Schedule"]
        )
    if data.get("SegmentId") is not None:
        out["segment_id"] = data["SegmentId"]
    if data.get("SegmentVersion") is not None:
        out["segment_version"] = data["SegmentVersion"]
    if data.get("State") is not None:
        import capo_pinpoint.types.campaign_state

        out["state"] = capo_pinpoint.types.campaign_state._deserialize_json(
            data["State"]
        )
    if data.get("tags") is not None:
        import capo_pinpoint.types.map_of__string

        out["tags"] = capo_pinpoint.types.map_of__string._deserialize_json(data["tags"])
    if data.get("TemplateConfiguration") is not None:
        import capo_pinpoint.types.template_configuration

        out["template_configuration"] = (
            capo_pinpoint.types.template_configuration._deserialize_json(
                data["TemplateConfiguration"]
            )
        )
    if data.get("TreatmentDescription") is not None:
        out["treatment_description"] = data["TreatmentDescription"]
    if data.get("TreatmentName") is not None:
        out["treatment_name"] = data["TreatmentName"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Priority") is not None:
        out["priority"] = data["Priority"]
    return out
