"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeAccountAttributesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.account_attribute_list
    import capo_pinpoint_sms_voice_v2.types.next_token


class DescribeAccountAttributesResult(TypedDict, closed=True):
    account_attributes: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.account_attribute_list.AccountAttributeList"
    ]
    """<p>An array of AccountAttributes objects.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeAccountAttributesResult:
    out: DescribeAccountAttributesResult = {}  # type: ignore[typeddict-item]
    if data.get("AccountAttributes") is not None:
        import capo_pinpoint_sms_voice_v2.types.account_attribute_list

        out["account_attributes"] = (
            capo_pinpoint_sms_voice_v2.types.account_attribute_list._deserialize_aws_json_1_0(
                data["AccountAttributes"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
