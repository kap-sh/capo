"""Generated from Smithy shape ``com.amazonaws.ec2#ImportVolumeRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.availability_zone_id
    import capo_ec2.types.boolean
    import capo_ec2.types.disk_image_detail
    import capo_ec2.types.string
    import capo_ec2.types.volume_detail


class ImportVolumeRequest(TypedDict, closed=True):
    availability_zone_id: NotRequired[
        "capo_ec2.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone for the resulting EBS volume.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> must be specified, but not both.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone for the resulting EBS volume.</p> <p>Either <code>AvailabilityZone</code> or <code>AvailabilityZoneId</code> must be specified, but not both.</p>"""
    image: NotRequired["capo_ec2.types.disk_image_detail.DiskImageDetail"]
    """<p>The disk image.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description of the volume.</p>"""
    volume: NotRequired["capo_ec2.types.volume_detail.VolumeDetail"]
    """<p>The volume size.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImportVolumeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "availability_zone_id" in value:
        pairs.append(
            (f"{key_prefix}AvailabilityZoneId", str(value["availability_zone_id"]))
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "availability_zone" in value:
        pairs.append((f"{key_prefix}AvailabilityZone", str(value["availability_zone"])))
    if "image" in value:
        import capo_ec2.types.disk_image_detail

        capo_ec2.types.disk_image_detail._serialize_ec2_query(
            value["image"], pairs, f"{key_prefix}Image"
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "volume" in value:
        import capo_ec2.types.volume_detail

        capo_ec2.types.volume_detail._serialize_ec2_query(
            value["volume"], pairs, f"{key_prefix}Volume"
        )


def _redact_sensitive(value: ImportVolumeRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "image" in value:
        import capo_ec2.types.disk_image_detail

        out["image"] = capo_ec2.types.disk_image_detail._redact_sensitive(
            value["image"]
        )
    return out
