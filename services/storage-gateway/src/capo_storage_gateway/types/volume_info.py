"""Generated from Smithy shape ``com.amazonaws.storagegateway#VolumeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.gateway_id
    import capo_storage_gateway.types.long
    import capo_storage_gateway.types.volume_arn
    import capo_storage_gateway.types.volume_attachment_status
    import capo_storage_gateway.types.volume_id
    import capo_storage_gateway.types.volume_type


class VolumeInfo(TypedDict, closed=True):
    volume_arn: NotRequired["capo_storage_gateway.types.volume_arn.VolumeARN"]
    """<p>The Amazon Resource Name (ARN) for the storage volume. For example, the following is a valid ARN:</p> <p> <code>arn:aws:storagegateway:us-east-2:111122223333:gateway/sgw-12A3456B/volume/vol-1122AABB</code> </p> <p>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-).</p>"""
    volume_id: NotRequired["capo_storage_gateway.types.volume_id.VolumeId"]
    """<p>The unique identifier assigned to the volume. This ID becomes part of the volume Amazon Resource Name (ARN), which you use as input for other operations.</p> <p>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-).</p>"""
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    gateway_id: NotRequired["capo_storage_gateway.types.gateway_id.GatewayId"]
    """<p>The unique identifier assigned to your gateway during activation. This ID becomes part of the gateway Amazon Resource Name (ARN), which you use as input for other operations.</p> <p>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-).</p>"""
    volume_type: NotRequired["capo_storage_gateway.types.volume_type.VolumeType"]
    """<p>One of the VolumeType enumeration values describing the type of the volume.</p>"""
    volume_size_in_bytes: "capo_storage_gateway.types.long.long"
    """<p>The size of the volume in bytes.</p> <p>Valid Values: 50 to 500 lowercase letters, numbers, periods (.), and hyphens (-).</p>"""
    volume_attachment_status: NotRequired[
        "capo_storage_gateway.types.volume_attachment_status.VolumeAttachmentStatus"
    ]
    """<p>One of the VolumeStatus values that indicates the state of the storage volume.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VolumeInfo:
    out: VolumeInfo = {}  # type: ignore[typeddict-item]
    if data.get("VolumeARN") is not None:
        out["volume_arn"] = data["VolumeARN"]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("GatewayId") is not None:
        out["gateway_id"] = data["GatewayId"]
    if data.get("VolumeType") is not None:
        out["volume_type"] = data["VolumeType"]
    if data.get("VolumeSizeInBytes") is not None:
        out["volume_size_in_bytes"] = data["VolumeSizeInBytes"]
    else:
        out["volume_size_in_bytes"] = 0
    if data.get("VolumeAttachmentStatus") is not None:
        out["volume_attachment_status"] = data["VolumeAttachmentStatus"]
    return out
