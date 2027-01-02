"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.destination_name


class GetDestinationRequest(TypedDict, closed=True):
    name: "capo_iot_managed_integrations.types.destination_name.DestinationName"
    """<p>The name of the customer-managed destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDestinationRequest) -> dict:
    out: dict = {}
    return out
