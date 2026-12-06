"""Generated from Smithy shape ``com.amazonaws.wickr#StartServerlessDataRetentionBotDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class StartServerlessDataRetentionBotDeviceResponse(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message indicating the result of the start operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartServerlessDataRetentionBotDeviceResponse) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> StartServerlessDataRetentionBotDeviceResponse:
    out: StartServerlessDataRetentionBotDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
