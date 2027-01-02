"""Generated from Smithy shape ``com.amazonaws.storagegateway#DeviceiSCSIAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.boolean2
    import capo_storage_gateway.types.integer
    import capo_storage_gateway.types.network_interface_id
    import capo_storage_gateway.types.target_arn


class DeviceiSCSIAttributes(TypedDict, closed=True):
    target_arn: NotRequired["capo_storage_gateway.types.target_arn.TargetARN"]
    """<p>Specifies the unique Amazon Resource Name (ARN) that encodes the iSCSI qualified name(iqn) of a tape drive or media changer target.</p>"""
    network_interface_id: NotRequired[
        "capo_storage_gateway.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The network interface identifier of the VTL device.</p>"""
    network_interface_port: "capo_storage_gateway.types.integer.integer"
    """<p>The port used to communicate with iSCSI VTL device targets.</p>"""
    chap_enabled: "capo_storage_gateway.types.boolean2.Boolean2"
    """<p>Indicates whether mutual CHAP is enabled for the iSCSI target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceiSCSIAttributes:
    out: DeviceiSCSIAttributes = {}  # type: ignore[typeddict-item]
    if data.get("TargetARN") is not None:
        out["target_arn"] = data["TargetARN"]
    if data.get("NetworkInterfaceId") is not None:
        out["network_interface_id"] = data["NetworkInterfaceId"]
    if data.get("NetworkInterfacePort") is not None:
        out["network_interface_port"] = data["NetworkInterfacePort"]
    else:
        out["network_interface_port"] = 0
    if data.get("ChapEnabled") is not None:
        out["chap_enabled"] = data["ChapEnabled"]
    else:
        out["chap_enabled"] = False
    return out
