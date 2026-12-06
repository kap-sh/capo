"""Generated from Smithy shape ``com.amazonaws.wickr#StopDataRetentionBotDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class StopDataRetentionBotDeviceResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the result of the stop operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDataRetentionBotDeviceResponse) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> StopDataRetentionBotDeviceResponse:
    out: StopDataRetentionBotDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
