"""Generated from Smithy shape ``com.amazonaws.mediaconnect#InputConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.interface_request


class InputConfigurationRequest(TypedDict, closed=True):
    input_port: NotRequired["int"]
    """<p> The port that you want the flow to listen on for an incoming media stream.</p>"""
    interface: NotRequired["capo_mediaconnect.types.interface_request.InterfaceRequest"]
    """<p> The VPC interface that you want to use for the incoming media stream.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InputConfigurationRequest) -> dict:
    out: dict = {}
    if "input_port" in value:
        out["inputPort"] = value["input_port"]
    if "interface" in value:
        import capo_mediaconnect.types.interface_request

        out["interface"] = capo_mediaconnect.types.interface_request._serialize_json(
            value["interface"]
        )
    return out
