"""Generated from Smithy shape ``com.amazonaws.storagegateway#VolumeiSCSIAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.boolean2
    import capo_storage_gateway.types.integer
    import capo_storage_gateway.types.network_interface_id
    import capo_storage_gateway.types.positive_int_object
    import capo_storage_gateway.types.target_arn


class VolumeiSCSIAttributes(TypedDict, closed=True):
    target_arn: NotRequired["capo_storage_gateway.types.target_arn.TargetARN"]
    """<p>The Amazon Resource Name (ARN) of the volume target.</p>"""
    network_interface_id: NotRequired[
        "capo_storage_gateway.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The network interface identifier.</p>"""
    network_interface_port: "capo_storage_gateway.types.integer.integer"
    """<p>The port used to communicate with iSCSI targets.</p>"""
    lun_number: NotRequired[
        "capo_storage_gateway.types.positive_int_object.PositiveIntObject"
    ]
    """<p>The logical disk number.</p>"""
    chap_enabled: "capo_storage_gateway.types.boolean2.Boolean2"
    """<p>Indicates whether mutual CHAP is enabled for the iSCSI target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VolumeiSCSIAttributes:
    out: VolumeiSCSIAttributes = {}  # type: ignore[typeddict-item]
    if data.get("TargetARN") is not None:
        out["target_arn"] = data["TargetARN"]
    if data.get("NetworkInterfaceId") is not None:
        out["network_interface_id"] = data["NetworkInterfaceId"]
    if data.get("NetworkInterfacePort") is not None:
        out["network_interface_port"] = data["NetworkInterfacePort"]
    else:
        out["network_interface_port"] = 0
    if data.get("LunNumber") is not None:
        out["lun_number"] = data["LunNumber"]
    if data.get("ChapEnabled") is not None:
        out["chap_enabled"] = data["ChapEnabled"]
    else:
        out["chap_enabled"] = False
    return out
