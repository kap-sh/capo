"""Generated from Smithy shape ``com.amazonaws.ec2#FailoverVolumesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_id_with_volume_resolver
    import capo_ec2.types.supplementary_availability_zone_id
    import capo_ec2.types.supplementary_availability_zone_name
    import capo_ec2.types.volume_id


class FailoverVolumesRequest(TypedDict, closed=True):
    volume_id: NotRequired["capo_ec2.types.volume_id.VolumeId"]
    """<p>The ID of the Multi-AZ volume to fail over. The Multi-AZ volume's active replica must be in the Availability Zone specified by <code>SourceActiveAvailabilityZone</code> or <code>SourceActiveAvailabilityZoneId</code>.</p> <p>Either <code>VolumeId</code> or <code>InstanceId</code> must be specified, but not both.</p>"""
    instance_id: NotRequired[
        "capo_ec2.types.instance_id_with_volume_resolver.InstanceIdWithVolumeResolver"
    ]
    """<p>The ID of the instance. The instance must be in the Availability Zone specified by <code>SourceActiveAvailabilityZone</code> or <code>SourceActiveAvailabilityZoneId</code>. EBS fails over all Multi-AZ volumes that are attached to the instance and have their active replica in the specified Availability Zone.</p> <p>Either <code>VolumeId</code> or <code>InstanceId</code> must be specified, but not both.</p>"""
    source_active_availability_zone: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_name.SupplementaryAvailabilityZoneName"
    ]
    """<p>The name of the Availability Zone that the volume's active replica is in, or that the instance is in. For example, <code>us-east-1a</code>.</p> <p>Either <code>SourceActiveAvailabilityZone</code> or <code>SourceActiveAvailabilityZoneId</code> must be specified, but not both.</p>"""
    source_active_availability_zone_id: NotRequired[
        "capo_ec2.types.supplementary_availability_zone_id.SupplementaryAvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone that the volume's active replica is in, or that the instance is in. For example, <code>use1-az1</code>.</p> <p>Either <code>SourceActiveAvailabilityZone</code> or <code>SourceActiveAvailabilityZoneId</code> must be specified, but not both.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FailoverVolumesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "volume_id" in value:
        pairs.append((f"{key_prefix}VolumeId", str(value["volume_id"])))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "source_active_availability_zone" in value:
        pairs.append(
            (
                f"{key_prefix}SourceActiveAvailabilityZone",
                str(value["source_active_availability_zone"]),
            )
        )
    if "source_active_availability_zone_id" in value:
        pairs.append(
            (
                f"{key_prefix}SourceActiveAvailabilityZoneId",
                str(value["source_active_availability_zone_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
