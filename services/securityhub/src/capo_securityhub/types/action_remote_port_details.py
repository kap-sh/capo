"""Generated from Smithy shape ``com.amazonaws.securityhub#ActionRemotePortDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class ActionRemotePortDetails(TypedDict, closed=True):
    port: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of the port.</p>"""
    port_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The port name of the remote connection.</p> <p>Length Constraints: 128.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActionRemotePortDetails) -> dict:
    out: dict = {}
    if "port" in value:
        out["Port"] = value["port"]
    if "port_name" in value:
        out["PortName"] = value["port_name"]
    return out


def _deserialize_json(data: dict) -> ActionRemotePortDetails:
    out: ActionRemotePortDetails = {}  # type: ignore[typeddict-item]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    if data.get("PortName") is not None:
        out["port_name"] = data["PortName"]
    return out
