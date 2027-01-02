"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeAccountLimitsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.account_limit_list
    import capo_pinpoint_sms_voice_v2.types.next_token


class DescribeAccountLimitsResult(TypedDict, closed=True):
    account_limits: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.account_limit_list.AccountLimitList"
    ]
    """<p>An array of AccountLimit objects that show the current spend limits.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeAccountLimitsResult:
    out: DescribeAccountLimitsResult = {}  # type: ignore[typeddict-item]
    if data.get("AccountLimits") is not None:
        import capo_pinpoint_sms_voice_v2.types.account_limit_list

        out["account_limits"] = (
            capo_pinpoint_sms_voice_v2.types.account_limit_list._deserialize_aws_json_1_0(
                data["AccountLimits"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
