"""Generated from Smithy shape ``com.amazonaws.pinpoint#ApplicationSettingsResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.application_settings_journey_limits
    import capo_pinpoint.types.campaign_hook
    import capo_pinpoint.types.campaign_limits
    import capo_pinpoint.types.quiet_time


class ApplicationSettingsResource(TypedDict, closed=True):
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    campaign_hook: NotRequired["capo_pinpoint.types.campaign_hook.CampaignHook"]
    """<p>The settings for the AWS Lambda function to invoke by default as a code hook for campaigns in the application. You can use this hook to customize segments that are used by campaigns in the application.</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date and time, in ISO 8601 format, when the application's settings were last modified.</p>"""
    limits: NotRequired["capo_pinpoint.types.campaign_limits.CampaignLimits"]
    """<p>The default sending limits for campaigns in the application.</p>"""
    quiet_time: NotRequired["capo_pinpoint.types.quiet_time.QuietTime"]
    """<p>The default quiet time for campaigns in the application. Quiet time is a specific time range when messages aren't sent to endpoints, if all the following conditions are met:</p> <ul><li><p>The EndpointDemographic.Timezone property of the endpoint is set to a valid value.</p></li> <li><p>The current time in the endpoint's time zone is later than or equal to the time specified by the QuietTime.Start property for the application (or a campaign or journey that has custom quiet time settings).</p></li> <li><p>The current time in the endpoint's time zone is earlier than or equal to the time specified by the QuietTime.End property for the application (or a campaign or journey that has custom quiet time settings).</p></li></ul> <p>If any of the preceding conditions isn't met, the endpoint will receive messages from a campaign or journey, even if quiet time is enabled.</p>"""
    journey_limits: NotRequired[
        "capo_pinpoint.types.application_settings_journey_limits.ApplicationSettingsJourneyLimits"
    ]
    """<p>The default sending limits for journeys in the application. These limits apply to each journey for the application but can be overridden, on a per journey basis, with the JourneyLimits resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationSettingsResource:
    out: ApplicationSettingsResource = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("CampaignHook") is not None:
        import capo_pinpoint.types.campaign_hook

        out["campaign_hook"] = capo_pinpoint.types.campaign_hook._deserialize_json(
            data["CampaignHook"]
        )
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("Limits") is not None:
        import capo_pinpoint.types.campaign_limits

        out["limits"] = capo_pinpoint.types.campaign_limits._deserialize_json(
            data["Limits"]
        )
    if data.get("QuietTime") is not None:
        import capo_pinpoint.types.quiet_time

        out["quiet_time"] = capo_pinpoint.types.quiet_time._deserialize_json(
            data["QuietTime"]
        )
    if data.get("JourneyLimits") is not None:
        import capo_pinpoint.types.application_settings_journey_limits

        out["journey_limits"] = (
            capo_pinpoint.types.application_settings_journey_limits._deserialize_json(
                data["JourneyLimits"]
            )
        )
    return out
