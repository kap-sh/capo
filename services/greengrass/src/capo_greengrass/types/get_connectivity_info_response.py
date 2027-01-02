"""Generated from Smithy shape ``com.amazonaws.greengrass#GetConnectivityInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_connectivity_info
    import capo_greengrass.types.__string


class GetConnectivityInfoResponse(TypedDict, closed=True):
    connectivity_info: NotRequired[
        "capo_greengrass.types.__list_of_connectivity_info.__listOfConnectivityInfo"
    ]
    """Connectivity info list."""
    message: NotRequired["capo_greengrass.types.__string.__string"]
    """A message about the connectivity info request."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectivityInfoResponse:
    out: GetConnectivityInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectivityInfo") is not None:
        import capo_greengrass.types.__list_of_connectivity_info

        out["connectivity_info"] = (
            capo_greengrass.types.__list_of_connectivity_info._deserialize_json(
                data["ConnectivityInfo"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
