"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeOptOutListsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.opt_out_list_information_list


class DescribeOptOutListsResult(TypedDict, closed=True):
    opt_out_lists: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.opt_out_list_information_list.OptOutListInformationList"
    ]
    """<p>An array of OptOutListInformation objects that contain the details for the requested OptOutLists.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeOptOutListsResult:
    out: DescribeOptOutListsResult = {}  # type: ignore[typeddict-item]
    if data.get("OptOutLists") is not None:
        import capo_pinpoint_sms_voice_v2.types.opt_out_list_information_list

        out["opt_out_lists"] = (
            capo_pinpoint_sms_voice_v2.types.opt_out_list_information_list._deserialize_aws_json_1_0(
                data["OptOutLists"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
