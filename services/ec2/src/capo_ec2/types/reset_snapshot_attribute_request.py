"""Generated from Smithy shape ``com.amazonaws.ec2#ResetSnapshotAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.snapshot_attribute_name
    import capo_ec2.types.snapshot_id


class ResetSnapshotAttributeRequest(TypedDict, closed=True):
    attribute: NotRequired[
        "capo_ec2.types.snapshot_attribute_name.SnapshotAttributeName"
    ]
    """<p>The attribute to reset. Currently, only the attribute for permission to create volumes can be reset.</p>"""
    snapshot_id: NotRequired["capo_ec2.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResetSnapshotAttributeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "attribute" in value:
        import capo_ec2.types.snapshot_attribute_name

        capo_ec2.types.snapshot_attribute_name._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
    if "snapshot_id" in value:
        pairs.append((f"{key_prefix}SnapshotId", str(value["snapshot_id"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
