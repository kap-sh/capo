"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#DescribeChannelModeratedByAppInstanceUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn


class DescribeChannelModeratedByAppInstanceUserRequest(TypedDict, closed=True):
    channel_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the moderated channel.</p>"""
    app_instance_user_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the user or bot in the moderated channel.</p>"""
    chime_bearer: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstanceUser</code> or <code>AppInstanceBot</code> that makes the API call.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeChannelModeratedByAppInstanceUserRequest) -> dict:
    out: dict = {}
    return out
