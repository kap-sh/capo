"""Generated from Smithy shape ``com.amazonaws.lightsail#CloseInstancePublicPortsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.port_info
    import capo_lightsail.types.resource_name


class CloseInstancePublicPortsRequest(TypedDict, closed=True):
    port_info: "capo_lightsail.types.port_info.PortInfo"
    """<p>An object to describe the ports to close for the specified instance.</p>"""
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the instance for which to close ports.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloseInstancePublicPortsRequest) -> dict:
    out: dict = {}
    import capo_lightsail.types.port_info

    out["portInfo"] = capo_lightsail.types.port_info._serialize_aws_json_1_1(
        value["port_info"]
    )
    out["instanceName"] = value["instance_name"]
    return out
