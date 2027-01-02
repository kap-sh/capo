"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeNotifyConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.max_results
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_filter_list
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_id_list


class DescribeNotifyConfigurationsRequest(TypedDict, closed=True):
    notify_configuration_ids: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_configuration_id_list.NotifyConfigurationIdList"
    ]
    """<p>An array of notify configuration IDs to describe.</p>"""
    filters: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.notify_configuration_filter_list.NotifyConfigurationFilterList"
    ]
    """<p>An array of NotifyConfigurationFilter objects to filter the results on.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""
    max_results: NotRequired["capo_pinpoint_sms_voice_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per each request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeNotifyConfigurationsRequest) -> dict:
    out: dict = {}
    if "notify_configuration_ids" in value:
        import capo_pinpoint_sms_voice_v2.types.notify_configuration_id_list

        out["NotifyConfigurationIds"] = (
            capo_pinpoint_sms_voice_v2.types.notify_configuration_id_list._serialize_aws_json_1_0(
                value["notify_configuration_ids"]
            )
        )
    if "filters" in value:
        import capo_pinpoint_sms_voice_v2.types.notify_configuration_filter_list

        out["Filters"] = (
            capo_pinpoint_sms_voice_v2.types.notify_configuration_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
