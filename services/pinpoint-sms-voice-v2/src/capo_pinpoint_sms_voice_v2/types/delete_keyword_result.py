"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DeleteKeywordResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.keyword
    import capo_pinpoint_sms_voice_v2.types.keyword_action
    import capo_pinpoint_sms_voice_v2.types.keyword_message


class DeleteKeywordResult(TypedDict, closed=True):
    origination_identity_arn: NotRequired["str"]
    """<p>The PhoneNumberArn or PoolArn that the keyword was associated with.</p>"""
    origination_identity: NotRequired["str"]
    """<p>The PhoneNumberId or PoolId that the keyword was associated with.</p>"""
    keyword: NotRequired["capo_pinpoint_sms_voice_v2.types.keyword.Keyword"]
    """<p>The keyword that was deleted.</p>"""
    keyword_message: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.keyword_message.KeywordMessage"
    ]
    """<p>The message that was associated with the deleted keyword.</p>"""
    keyword_action: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.keyword_action.KeywordAction"
    ]
    """<p>The action that was associated with the deleted keyword.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteKeywordResult:
    out: DeleteKeywordResult = {}  # type: ignore[typeddict-item]
    if data.get("OriginationIdentityArn") is not None:
        out["origination_identity_arn"] = data["OriginationIdentityArn"]
    if data.get("OriginationIdentity") is not None:
        out["origination_identity"] = data["OriginationIdentity"]
    if data.get("Keyword") is not None:
        out["keyword"] = data["Keyword"]
    if data.get("KeywordMessage") is not None:
        out["keyword_message"] = data["KeywordMessage"]
    if data.get("KeywordAction") is not None:
        out["keyword_action"] = data["KeywordAction"]
    return out
