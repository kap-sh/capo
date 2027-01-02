"""Generated from Smithy shape ``com.amazonaws.cloudtrail#UpdateChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.channel_arn
    import capo_cloudtrail.types.channel_name
    import capo_cloudtrail.types.destinations
    import capo_cloudtrail.types.source


class UpdateChannelResponse(TypedDict, closed=True):
    channel_arn: NotRequired["capo_cloudtrail.types.channel_arn.ChannelArn"]
    """<p>The ARN of the channel that was updated.</p>"""
    name: NotRequired["capo_cloudtrail.types.channel_name.ChannelName"]
    """<p>The name of the channel that was updated.</p>"""
    source: NotRequired["capo_cloudtrail.types.source.Source"]
    """<p>The event source of the channel that was updated.</p>"""
    destinations: NotRequired["capo_cloudtrail.types.destinations.Destinations"]
    """<p>The event data stores that log events arriving through the channel.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateChannelResponse:
    out: UpdateChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelArn") is not None:
        out["channel_arn"] = data["ChannelArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    if data.get("Destinations") is not None:
        import capo_cloudtrail.types.destinations

        out["destinations"] = (
            capo_cloudtrail.types.destinations._deserialize_aws_json_1_1(
                data["Destinations"]
            )
        )
    return out
