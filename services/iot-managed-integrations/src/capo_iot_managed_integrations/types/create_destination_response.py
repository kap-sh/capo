"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.destination_name


class CreateDestinationResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_iot_managed_integrations.types.destination_name.DestinationName"
    ]
    """<p>The name of the customer-managed destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDestinationResponse:
    out: CreateDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
