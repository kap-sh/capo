"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateNetworkConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_status


class CreateNetworkConnectorResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
    """<p>The status of the network connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNetworkConnectorResponse:
    out: CreateNetworkConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.network_connector_status

        out["status"] = (
            capo_amplifygen3.types.network_connector_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus", ""
        )
    return out
