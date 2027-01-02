"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeRegistrationVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.max_results
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.registration_id_or_arn
    import capo_pinpoint_sms_voice_v2.types.registration_version_filter_list
    import capo_pinpoint_sms_voice_v2.types.registration_version_number_list


class DescribeRegistrationVersionsRequest(TypedDict, closed=True):
    registration_id: (
        "capo_pinpoint_sms_voice_v2.types.registration_id_or_arn.RegistrationIdOrArn"
    )
    """<p>The unique identifier for the registration.</p>"""
    version_numbers: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.registration_version_number_list.RegistrationVersionNumberList"
    ]
    """<p>An array of registration version numbers.</p>"""
    filters: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.registration_version_filter_list.RegistrationVersionFilterList"
    ]
    """<p>An array of RegistrationVersionFilter objects to filter the results.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""
    max_results: NotRequired["capo_pinpoint_sms_voice_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per each request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeRegistrationVersionsRequest) -> dict:
    out: dict = {}
    out["RegistrationId"] = value["registration_id"]
    if "version_numbers" in value:
        import capo_pinpoint_sms_voice_v2.types.registration_version_number_list

        out["VersionNumbers"] = (
            capo_pinpoint_sms_voice_v2.types.registration_version_number_list._serialize_aws_json_1_0(
                value["version_numbers"]
            )
        )
    if "filters" in value:
        import capo_pinpoint_sms_voice_v2.types.registration_version_filter_list

        out["Filters"] = (
            capo_pinpoint_sms_voice_v2.types.registration_version_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
