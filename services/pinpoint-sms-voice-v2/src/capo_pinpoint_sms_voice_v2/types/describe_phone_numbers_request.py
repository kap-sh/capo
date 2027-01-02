"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribePhoneNumbersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.max_results
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.owner
    import capo_pinpoint_sms_voice_v2.types.phone_number_filter_list
    import capo_pinpoint_sms_voice_v2.types.phone_number_id_list


class DescribePhoneNumbersRequest(TypedDict, closed=True):
    phone_number_ids: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.phone_number_id_list.PhoneNumberIdList"
    ]
    """<p>The unique identifier of phone numbers to find information about. This is an array of strings that can be either the PhoneNumberId or PhoneNumberArn.</p> <important> <p>If you are using a shared End User Messaging SMS resource then you must use the full Amazon Resource Name(ARN).</p> </important>"""
    filters: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.phone_number_filter_list.PhoneNumberFilterList"
    ]
    """<p>An array of PhoneNumberFilter objects to filter the results.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""
    max_results: NotRequired["capo_pinpoint_sms_voice_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per each request.</p>"""
    owner: NotRequired["capo_pinpoint_sms_voice_v2.types.owner.Owner"]
    """<p>Use <code>SELF</code> to filter the list of phone numbers to ones your account owns or use <code>SHARED</code> to filter on phone numbers shared with your account. The <code>Owner</code> and <code>PhoneNumberIds</code> parameters can't be used at the same time.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribePhoneNumbersRequest) -> dict:
    out: dict = {}
    if "phone_number_ids" in value:
        import capo_pinpoint_sms_voice_v2.types.phone_number_id_list

        out["PhoneNumberIds"] = (
            capo_pinpoint_sms_voice_v2.types.phone_number_id_list._serialize_aws_json_1_0(
                value["phone_number_ids"]
            )
        )
    if "filters" in value:
        import capo_pinpoint_sms_voice_v2.types.phone_number_filter_list

        out["Filters"] = (
            capo_pinpoint_sms_voice_v2.types.phone_number_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "owner" in value:
        out["Owner"] = value["owner"]
    return out
