"""Generated from Smithy shape ``com.amazonaws.mediaconnect#InputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.interface


class InputConfiguration(TypedDict, closed=True):
    input_ip: NotRequired["str"]
    """<p> The IP address that the flow listens on for incoming content for a media stream.</p>"""
    input_port: NotRequired["int"]
    """<p> The port that the flow listens on for an incoming media stream.</p>"""
    interface: NotRequired["capo_mediaconnect.types.interface.Interface"]
    """<p> The VPC interface where the media stream comes in from.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputConfiguration:
    out: InputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("inputIp") is not None:
        out["input_ip"] = data["inputIp"]
    if data.get("inputPort") is not None:
        out["input_port"] = data["inputPort"]
    if data.get("interface") is not None:
        import capo_mediaconnect.types.interface

        out["interface"] = capo_mediaconnect.types.interface._deserialize_json(
            data["interface"]
        )
    return out
