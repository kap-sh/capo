"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteNetworkConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_status


class DeleteNetworkConnectorResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
    """<p>The status of the network connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNetworkConnectorResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.network_connector_status

    out["Status"] = capo_amplifygen3.types.network_connector_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> DeleteNetworkConnectorResponse:
    out: DeleteNetworkConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.network_connector_status

        out["status"] = (
            capo_amplifygen3.types.network_connector_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus", ""
        )
    return out
