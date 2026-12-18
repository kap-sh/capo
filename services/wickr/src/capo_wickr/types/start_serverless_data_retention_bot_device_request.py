"""Generated from Smithy shape ``com.amazonaws.wickr#StartServerlessDataRetentionBotDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class StartServerlessDataRetentionBotDeviceRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which to start the serverless data retention bot device.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartServerlessDataRetentionBotDeviceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StartServerlessDataRetentionBotDeviceRequest:
    out: StartServerlessDataRetentionBotDeviceRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    return out
