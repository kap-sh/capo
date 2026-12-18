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
def serialize_json(value: AssociateDiskInput) -> dict:
    out: dict = {}
    out["DiskIdentifier"] = value["disk_identifier"]
    import capo_backup_external.types.disk_type

    out["DiskType"] = capo_backup_external.types.disk_type.serialize_json(
        value["disk_type"]
    )
    return out


def deserialize_json(data: dict) -> AssociateDiskInput:
    out: AssociateDiskInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("NodeArn") is not None:
        out["node_arn"] = data["NodeArn"]
    else:
        out["node_arn"] = ""
    if data.get("DiskIdentifier") is not None:
        out["disk_identifier"] = data["DiskIdentifier"]
    else:
        out["disk_identifier"] = ""
    if data.get("DiskType") is not None:
        import capo_backup_external.types.disk_type

        out["disk_type"] = capo_backup_external.types.disk_type.deserialize_json(
            data["DiskType"]
        )
    else:
        import typing

        out["disk_type"] = typing.cast(
            "capo_backup_external.types.disk_type.DiskType", ""
        )
    return out
