"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeKeywordsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.keyword_information_list
    import capo_pinpoint_sms_voice_v2.types.next_token


class DescribeKeywordsResult(TypedDict, closed=True):
    origination_identity_arn: NotRequired["str"]
    """<p>The PhoneNumberArn or PoolArn that is associated with the OriginationIdentity. </p>"""
    origination_identity: NotRequired["str"]
    """<p>The PhoneNumberId or PoolId that is associated with the OriginationIdentity.</p>"""
    keywords: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.keyword_information_list.KeywordInformationList"
    ]
    """<p>An array of KeywordInformation objects that contain the results.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeKeywordsResult:
    out: DescribeKeywordsResult = {}  # type: ignore[typeddict-item]
    if data.get("OriginationIdentityArn") is not None:
        out["origination_identity_arn"] = data["OriginationIdentityArn"]
    if data.get("OriginationIdentity") is not None:
        out["origination_identity"] = data["OriginationIdentity"]
    if data.get("Keywords") is not None:
        import capo_pinpoint_sms_voice_v2.types.keyword_information_list

        out["keywords"] = (
            capo_pinpoint_sms_voice_v2.types.keyword_information_list._deserialize_aws_json_1_0(
                data["Keywords"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
