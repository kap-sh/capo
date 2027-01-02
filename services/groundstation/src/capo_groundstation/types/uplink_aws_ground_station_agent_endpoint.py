"""Generated from Smithy shape ``com.amazonaws.groundstation#UplinkAwsGroundStationAgentEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.safe_name
    import capo_groundstation.types.uplink_dataflow_details


class UplinkAwsGroundStationAgentEndpoint(TypedDict, closed=True):
    name: "capo_groundstation.types.safe_name.SafeName"
    """<p>Uplink dataflow endpoint name</p>"""
    dataflow_details: (
        "capo_groundstation.types.uplink_dataflow_details.UplinkDataflowDetails"
    )
    """<p>Dataflow details for the uplink endpoint</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UplinkAwsGroundStationAgentEndpoint) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_groundstation.types.uplink_dataflow_details

    out["dataflowDetails"] = (
        capo_groundstation.types.uplink_dataflow_details._serialize_json(
            value["dataflow_details"]
        )
    )
    return out
