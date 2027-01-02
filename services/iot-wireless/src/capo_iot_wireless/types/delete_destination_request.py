"""Generated from Smithy shape ``com.amazonaws.iotwireless#DeleteDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.destination_name


class DeleteDestinationRequest(TypedDict, closed=True):
    name: "capo_iot_wireless.types.destination_name.DestinationName"
    """<p>The name of the resource to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDestinationRequest) -> dict:
    out: dict = {}
    return out
