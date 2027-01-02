"""Generated from Smithy shape ``com.amazonaws.cloudtrail#DeleteChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.channel_arn


class DeleteChannelRequest(TypedDict, closed=True):
    channel: "capo_cloudtrail.types.channel_arn.ChannelArn"
    """<p>The ARN or the <code>UUID</code> value of the channel that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteChannelRequest) -> dict:
    out: dict = {}
    out["Channel"] = value["channel"]
    return out
