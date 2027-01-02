"""Generated from Smithy shape ``com.amazonaws.guardduty#RemotePortDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class RemotePortDetails(TypedDict, closed=True):
    port: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The port number of the remote connection.</p>"""
    port_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>The port name of the remote connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemotePortDetails:
    out: RemotePortDetails = {}  # type: ignore[typeddict-item]
    if data.get("port") is not None:
        out["port"] = data["port"]
    if data.get("portName") is not None:
        out["port_name"] = data["portName"]
    return out
