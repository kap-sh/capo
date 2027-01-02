"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#GetSignalingChannelEndpointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.resource_endpoint_list


class GetSignalingChannelEndpointOutput(TypedDict, closed=True):
    resource_endpoint_list: NotRequired[
        "capo_kinesis_video.types.resource_endpoint_list.ResourceEndpointList"
    ]
    """<p>A list of endpoints for the specified signaling channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSignalingChannelEndpointOutput:
    out: GetSignalingChannelEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceEndpointList") is not None:
        import capo_kinesis_video.types.resource_endpoint_list

        out["resource_endpoint_list"] = (
            capo_kinesis_video.types.resource_endpoint_list._deserialize_json(
                data["ResourceEndpointList"]
            )
        )
    return out
