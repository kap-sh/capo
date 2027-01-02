"""Generated from Smithy shape ``com.amazonaws.backupexternal#AssociateDiskInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.disk_type
    import capo_backup_external.types.node_arn


class AssociateDiskInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    node_arn: "capo_backup_external.types.node_arn.NodeArn"
    """The Amazon Resource Name (ARN) of the appliance node."""
    disk_identifier: "str"
    """The identifier of the disk attached to the appliance node."""
    disk_type: "capo_backup_external.types.disk_type.DiskType"
    """The type of storage provided by the disk."""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateDiskInput) -> dict:
    out: dict = {}
    out["DiskIdentifier"] = value["disk_identifier"]
    import capo_backup_external.types.disk_type

    out["DiskType"] = capo_backup_external.types.disk_type._serialize_json(
        value["disk_type"]
    )
    return out
