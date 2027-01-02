"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeSenderIdsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.sender_id_information_list


class DescribeSenderIdsResult(TypedDict, closed=True):
    sender_ids: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.sender_id_information_list.SenderIdInformationList"
    ]
    """<p>An array of SernderIdInformation objects that contain the details for the requested SenderIds.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeSenderIdsResult:
    out: DescribeSenderIdsResult = {}  # type: ignore[typeddict-item]
    if data.get("SenderIds") is not None:
        import capo_pinpoint_sms_voice_v2.types.sender_id_information_list

        out["sender_ids"] = (
            capo_pinpoint_sms_voice_v2.types.sender_id_information_list._deserialize_aws_json_1_0(
                data["SenderIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
