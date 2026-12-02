"""Generated from Smithy shape ``com.amazonaws.amplifygen3#NetworkConnectorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_arn
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.network_connector_status


class NetworkConnectorSummary(TypedDict, closed=True):
    network_connector_name: (
        "capo_amplifygen3.types.network_connector_name.NetworkConnectorName"
    )
    """<p>The name of the network connector.</p>"""
    network_connector_arn: (
        "capo_amplifygen3.types.network_connector_arn.NetworkConnectorArn"
    )
    """<p>The Amazon Resource Name (ARN) of the network connector.</p>"""
    status: "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
    """<p>The status of the network connector.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NetworkConnectorSummary) -> dict:
    out: dict = {}
    out["NetworkConnectorName"] = value["network_connector_name"]
    out["NetworkConnectorArn"] = value["network_connector_arn"]
    import capo_amplifygen3.types.network_connector_status

    out["Status"] = capo_amplifygen3.types.network_connector_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    return out


def deserialize_json(data: dict) -> NetworkConnectorSummary:
    out: NetworkConnectorSummary = {}  # type: ignore[typeddict-item]
    if data.get("NetworkConnectorName") is not None:
        out["network_connector_name"] = data["NetworkConnectorName"]
    else:
        out["network_connector_name"] = ""
    if data.get("NetworkConnectorArn") is not None:
        out["network_connector_arn"] = data["NetworkConnectorArn"]
    else:
        out["network_connector_arn"] = ""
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
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    return out
