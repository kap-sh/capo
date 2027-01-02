"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ResourceEndpointListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_protocol
    import capo_kinesis_video.types.resource_endpoint


class ResourceEndpointListItem(TypedDict, closed=True):
    protocol: NotRequired["capo_kinesis_video.types.channel_protocol.ChannelProtocol"]
    """<p>The protocol of the signaling channel returned by the <code>GetSignalingChannelEndpoint</code> API.</p>"""
    resource_endpoint: NotRequired[
        "capo_kinesis_video.types.resource_endpoint.ResourceEndpoint"
    ]
    """<p>The endpoint of the signaling channel returned by the <code>GetSignalingChannelEndpoint</code> API.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceEndpointListItem:
    out: ResourceEndpointListItem = {}  # type: ignore[typeddict-item]
    if data.get("Protocol") is not None:
        import capo_kinesis_video.types.channel_protocol

        out["protocol"] = capo_kinesis_video.types.channel_protocol._deserialize_json(
            data["Protocol"]
        )
    if data.get("ResourceEndpoint") is not None:
        out["resource_endpoint"] = data["ResourceEndpoint"]
    return out
