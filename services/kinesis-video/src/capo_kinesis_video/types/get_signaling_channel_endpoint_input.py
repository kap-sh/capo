"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#GetSignalingChannelEndpointInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_arn
    import capo_kinesis_video.types.single_master_channel_endpoint_configuration


class GetSignalingChannelEndpointInput(TypedDict, closed=True):
    channel_arn: "capo_kinesis_video.types.resource_arn.ResourceARN"
    """<p>The Amazon Resource Name (ARN) of the signalling channel for which you want to get an endpoint.</p>"""
    single_master_channel_endpoint_configuration: NotRequired[
        "capo_kinesis_video.types.single_master_channel_endpoint_configuration.SingleMasterChannelEndpointConfiguration"
    ]
    """<p>A structure containing the endpoint configuration for the <code>SINGLE_MASTER</code> channel type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSignalingChannelEndpointInput) -> dict:
    out: dict = {}
    out["ChannelARN"] = value["channel_arn"]
    if "single_master_channel_endpoint_configuration" in value:
        import capo_kinesis_video.types.single_master_channel_endpoint_configuration

        out["SingleMasterChannelEndpointConfiguration"] = (
            capo_kinesis_video.types.single_master_channel_endpoint_configuration._serialize_json(
                value["single_master_channel_endpoint_configuration"]
            )
        )
    return out
