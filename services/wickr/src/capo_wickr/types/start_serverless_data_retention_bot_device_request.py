"""Generated from Smithy shape ``com.amazonaws.wickr#StartServerlessDataRetentionBotDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class StartServerlessDataRetentionBotDeviceRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which to start the serverless data retention bot device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartServerlessDataRetentionBotDeviceRequest) -> dict:
    out: dict = {}
    return out
