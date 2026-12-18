"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateBridgeOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge_arn
    import capo_mediaconnect.types.update_bridge_network_output_request


class UpdateBridgeOutputRequest(TypedDict, closed=True):
    bridge_arn: "capo_mediaconnect.types.bridge_arn.BridgeArn"
    """<p> The Amazon Resource Name (ARN) of the bridge that you want to update.</p>"""
    network_output: NotRequired[
        "capo_mediaconnect.types.update_bridge_network_output_request.UpdateBridgeNetworkOutputRequest"
    ]
    """<p> The network of the bridge output. </p>"""
    output_name: "str"
    """<p> Tname of the output that you want to update. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateBridgeOutputRequest) -> dict:
    out: dict = {}
    if "network_output" in value:
        import capo_mediaconnect.types.update_bridge_network_output_request

        out["networkOutput"] = (
            capo_mediaconnect.types.update_bridge_network_output_request.serialize_json(
                value["network_output"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateBridgeOutputRequest:
    out: UpdateBridgeOutputRequest = {}  # type: ignore[typeddict-item]
    if data.get("BridgeArn") is not None:
        out["bridge_arn"] = data["BridgeArn"]
    else:
        out["bridge_arn"] = ""
    if data.get("networkOutput") is not None:
        import capo_mediaconnect.types.update_bridge_network_output_request

        out["network_output"] = (
            capo_mediaconnect.types.update_bridge_network_output_request.deserialize_json(
                data["networkOutput"]
            )
        )
    if data.get("OutputName") is not None:
        out["output_name"] = data["OutputName"]
    else:
        out["output_name"] = ""
    return out
