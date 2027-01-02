"""Generated from Smithy shape ``com.amazonaws.ivs#DeleteChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.channel_arn


class DeleteChannelRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.channel_arn.ChannelArn"
    """<p>ARN of the channel to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteChannelRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
