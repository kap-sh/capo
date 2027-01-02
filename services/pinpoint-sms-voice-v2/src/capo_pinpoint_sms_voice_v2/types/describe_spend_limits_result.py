"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeSpendLimitsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.spend_limit_list


class DescribeSpendLimitsResult(TypedDict, closed=True):
    spend_limits: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.spend_limit_list.SpendLimitList"
    ]
    """<p>An array of SpendLimit objects that contain the details for the requested spend limits.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeSpendLimitsResult:
    out: DescribeSpendLimitsResult = {}  # type: ignore[typeddict-item]
    if data.get("SpendLimits") is not None:
        import capo_pinpoint_sms_voice_v2.types.spend_limit_list

        out["spend_limits"] = (
            capo_pinpoint_sms_voice_v2.types.spend_limit_list._deserialize_aws_json_1_0(
                data["SpendLimits"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
