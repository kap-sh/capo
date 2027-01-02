"""Generated from Smithy shape ``com.amazonaws.cloudtrail#CreateChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.channel_arn
    import capo_cloudtrail.types.channel_name
    import capo_cloudtrail.types.destinations
    import capo_cloudtrail.types.source
    import capo_cloudtrail.types.tags_list


class CreateChannelResponse(TypedDict, closed=True):
    channel_arn: NotRequired["capo_cloudtrail.types.channel_arn.ChannelArn"]
    """<p>The Amazon Resource Name (ARN) of the new channel.</p>"""
    name: NotRequired["capo_cloudtrail.types.channel_name.ChannelName"]
    """<p>The name of the new channel.</p>"""
    source: NotRequired["capo_cloudtrail.types.source.Source"]
    """<p>The partner or external event source name.</p>"""
    destinations: NotRequired["capo_cloudtrail.types.destinations.Destinations"]
    """<p>The event data stores that log the events arriving through the channel.</p>"""
    tags: NotRequired["capo_cloudtrail.types.tags_list.TagsList"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateChannelResponse:
    out: CreateChannelResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("Tags") is not None:
        import capo_cloudtrail.types.tags_list

        out["tags"] = capo_cloudtrail.types.tags_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
