"""Generated from Smithy shape ``com.amazonaws.wickr#StopDataRetentionBotDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id


class StopDataRetentionBotDeviceRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which to stop the data retention bot device.</p>"""
    data_retention_type: "capo_wickr.types.generic_string.GenericString"
    """<p>The type of data retention bot device to stop. Valid values are serverless or dockerimage.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDataRetentionBotDeviceRequest) -> dict:
    out: dict = {}
    out["dataRetentionType"] = value["data_retention_type"]
    return out


def deserialize_json(data: dict) -> StopDataRetentionBotDeviceRequest:
    out: StopDataRetentionBotDeviceRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("dataRetentionType") is not None:
        out["data_retention_type"] = data["dataRetentionType"]
    else:
        out["data_retention_type"] = ""
    return out
