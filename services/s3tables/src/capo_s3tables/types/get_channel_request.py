"""Generated from Smithy shape ``com.amazonaws.s3tables#GetChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.channel_id
    import capo_s3tables.types.table_arn


class GetChannelRequest(TypedDict, closed=True):
    table_arn: "capo_s3tables.types.table_arn.TableARN"
    """<p>The Amazon Resource Name (ARN) of the table that the channel belongs to.</p>"""
    channel_id: NotRequired["capo_s3tables.types.channel_id.ChannelId"]
    """<p>The identifier of the channel whose state you want to get. If you don't specify a channel, the operation uses <code>default</code>. Only <code>default</code> is supported.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetChannelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetChannelRequest:
    out: GetChannelRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableARN") is not None:
        out["table_arn"] = data["tableARN"]
    else:
        out["table_arn"] = ""
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    return out
