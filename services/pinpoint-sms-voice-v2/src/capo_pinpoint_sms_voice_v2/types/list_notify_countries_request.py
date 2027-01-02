"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ListNotifyCountriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.max_results
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_tier
    import capo_pinpoint_sms_voice_v2.types.notify_enabled_channels_list
    import capo_pinpoint_sms_voice_v2.types.notify_use_case_list


class ListNotifyCountriesRequest(TypedDict, closed=True):
    channels: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_enabled_channels_list.NotifyEnabledChannelsList"
    ]
    """<p>An array of channels to filter the results by.</p>"""
    use_cases: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_use_case_list.NotifyUseCaseList"
    ]
    """<p>An array of use cases to filter the results by.</p>"""
    tier: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_configuration_tier.NotifyConfigurationTier"
    ]
    """<p>The tier to filter the results by.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""
    max_results: NotRequired["capo_pinpoint_sms_voice_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per each request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListNotifyCountriesRequest) -> dict:
    out: dict = {}
    if "channels" in value:
        import capo_pinpoint_sms_voice_v2.types.notify_enabled_channels_list

        out["Channels"] = (
            capo_pinpoint_sms_voice_v2.types.notify_enabled_channels_list._serialize_aws_json_1_0(
                value["channels"]
            )
        )
    if "use_cases" in value:
        import capo_pinpoint_sms_voice_v2.types.notify_use_case_list

        out["UseCases"] = (
            capo_pinpoint_sms_voice_v2.types.notify_use_case_list._serialize_aws_json_1_0(
                value["use_cases"]
            )
        )
    if "tier" in value:
        out["Tier"] = value["tier"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
