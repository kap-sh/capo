"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SetRcsMessageSpendLimitOverrideRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.monthly_limit


class SetRcsMessageSpendLimitOverrideRequest(TypedDict, closed=True):
    monthly_limit: "capo_pinpoint_sms_voice_v2.types.monthly_limit.MonthlyLimit"
    """<p>The new monthly limit to enforce on RCS message spending.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SetRcsMessageSpendLimitOverrideRequest) -> dict:
    out: dict = {}
    out["MonthlyLimit"] = value["monthly_limit"]
    return out
