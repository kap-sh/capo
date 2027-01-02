"""Generated from Smithy shape ``com.amazonaws.ec2#DetachVolumeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_id_for_resolver
    import capo_ec2.types.string
    import capo_ec2.types.volume_id_with_resolver


class DetachVolumeRequest(TypedDict, closed=True):
    device: NotRequired["capo_ec2.types.string.String"]
    """<p>The device name.</p>"""
    force: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Forces detachment if the previous detachment attempt did not occur cleanly (for example, logging into an instance, unmounting the volume, and detaching normally). This option can lead to data loss or a corrupted file system. Use this option only as a last resort to detach a volume from a failed instance. The instance won't have an opportunity to flush file system caches or file system metadata. If you use this option, you must perform file system check and repair procedures.</p>"""
    instance_id: NotRequired[
        "capo_ec2.types.instance_id_for_resolver.InstanceIdForResolver"
    ]
    """<p>The ID of the instance. If you are detaching a Multi-Attach enabled volume, you must specify an instance ID.</p>"""
    volume_id: NotRequired[
        "capo_ec2.types.volume_id_with_resolver.VolumeIdWithResolver"
    ]
    """<p>The ID of the volume.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DetachVolumeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "device" in value:
        pairs.append((f"{key_prefix}Device", str(value["device"])))
    if "force" in value:
        pairs.append((f"{key_prefix}Force", "true" if value["force"] else "false"))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "volume_id" in value:
        pairs.append((f"{key_prefix}VolumeId", str(value["volume_id"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
