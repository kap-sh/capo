"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteNetworkConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_name


class DeleteNetworkConnectorRequest(TypedDict, closed=True):
    network_connector_name: (
        "capo_amplifygen3.types.network_connector_name.NetworkConnectorName"
    )
    """<p>The name of the network connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNetworkConnectorRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNetworkConnectorRequest:
    out: DeleteNetworkConnectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectorName") is not None:
        out["network_connector_name"] = data["NetworkConnectorName"]
    else:
        out["network_connector_name"] = ""
    return out
