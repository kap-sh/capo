"""Generated from Smithy shape ``com.amazonaws.ec2#ModifySnapshotTierRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.snapshot_id
    import capo_ec2.types.target_storage_tier


class ModifySnapshotTierRequest(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_ec2.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot.</p>"""
    storage_tier: NotRequired["capo_ec2.types.target_storage_tier.TargetStorageTier"]
    """<p>The name of the storage tier. You must specify <code>archive</code>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifySnapshotTierRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "snapshot_id" in value:
        pairs.append((f"{key_prefix}SnapshotId", str(value["snapshot_id"])))
    if "storage_tier" in value:
        import capo_ec2.types.target_storage_tier

        capo_ec2.types.target_storage_tier._serialize_ec2_query(
            value["storage_tier"], pairs, f"{key_prefix}StorageTier"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
