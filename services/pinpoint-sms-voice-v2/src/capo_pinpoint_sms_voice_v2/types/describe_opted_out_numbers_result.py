"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeOptedOutNumbersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.opt_out_list_name
    import capo_pinpoint_sms_voice_v2.types.opted_out_number_information_list


class DescribeOptedOutNumbersResult(TypedDict, closed=True):
    opt_out_list_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the OptOutList.</p>"""
    opt_out_list_name: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.opt_out_list_name.OptOutListName"
    ]
    """<p>The name of the OptOutList.</p>"""
    opted_out_numbers: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.opted_out_number_information_list.OptedOutNumberInformationList"
    ]
    """<p>An array of OptedOutNumbersInformation objects that provide information about the requested OptedOutNumbers.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeOptedOutNumbersResult:
    out: DescribeOptedOutNumbersResult = {}  # type: ignore[typeddict-item]
    if data.get("OptOutListArn") is not None:
        out["opt_out_list_arn"] = data["OptOutListArn"]
    if data.get("OptOutListName") is not None:
        out["opt_out_list_name"] = data["OptOutListName"]
    if data.get("OptedOutNumbers") is not None:
        import capo_pinpoint_sms_voice_v2.types.opted_out_number_information_list

        out["opted_out_numbers"] = (
            capo_pinpoint_sms_voice_v2.types.opted_out_number_information_list._deserialize_aws_json_1_0(
                data["OptedOutNumbers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
