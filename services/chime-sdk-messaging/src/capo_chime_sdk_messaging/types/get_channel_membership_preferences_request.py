"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#GetChannelMembershipPreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn


class GetChannelMembershipPreferencesRequest(TypedDict, closed=True):
    channel_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the channel.</p>"""
    member_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The <code>AppInstanceUserArn</code> of the member retrieving the preferences.</p>"""
    chime_bearer: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstanceUser</code> or <code>AppInstanceBot</code> that makes the API call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetChannelMembershipPreferencesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetChannelMembershipPreferencesRequest:
    out: GetChannelMembershipPreferencesRequest = {}  # type: ignore[typeddict-item]
    if data.get("ChannelArn") is not None:
        out["channel_arn"] = data["ChannelArn"]
    else:
        out["channel_arn"] = ""
    if data.get("MemberArn") is not None:
        out["member_arn"] = data["MemberArn"]
    else:
        out["member_arn"] = ""
    return out
