"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDisk``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string
    import capo_drs.types.ebs_volume_id
    import capo_drs.types.positive_integer


class RecoveryInstanceDisk(TypedDict, closed=True):
    internal_device_name: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The internal device name of this disk. This is the name that is visible on the machine itself and not from the EC2 console.</p>"""
    bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The amount of storage on the disk in bytes.</p>"""
    ebs_volume_id: NotRequired["capo_drs.types.ebs_volume_id.EbsVolumeID"]
    """<p>The EBS Volume ID of this disk.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecoveryInstanceDisk:
    out: RecoveryInstanceDisk = {}  # type: ignore[typeddict-item]
    if data.get("internalDeviceName") is not None:
        out["internal_device_name"] = data["internalDeviceName"]
    if data.get("bytes") is not None:
        out["bytes"] = data["bytes"]
    else:
        out["bytes"] = 0
    if data.get("ebsVolumeID") is not None:
        out["ebs_volume_id"] = data["ebsVolumeID"]
    return out
