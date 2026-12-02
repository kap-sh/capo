"""Generated from Smithy shape ``com.amazonaws.backupexternal#VerifiedApplianceNodeListMember``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.node_arn
    import capo_backup_external.types.node_management_status


class VerifiedApplianceNodeListMember(TypedDict, closed=True):
    node_arn: "capo_backup_external.types.node_arn.NodeArn"
    """The Amazon Resource Name (ARN) of the appliance node."""
    node_management_status: (
        "capo_backup_external.types.node_management_status.NodeManagementStatus"
    )
    """The management status of the appliance node."""


# --- restJson1 ser/de ---
def serialize_json(value: VerifiedApplianceNodeListMember) -> dict:
    out: dict = {}
    out["NodeArn"] = value["node_arn"]
    import capo_backup_external.types.node_management_status

    out["NodeManagementStatus"] = (
        capo_backup_external.types.node_management_status.serialize_json(
            value["node_management_status"]
        )
    )
    return out


def deserialize_json(data: dict) -> VerifiedApplianceNodeListMember:
    out: VerifiedApplianceNodeListMember = {}  # type: ignore[typeddict-item]
    if data.get("NodeArn") is not None:
        out["node_arn"] = data["NodeArn"]
    else:
        out["node_arn"] = ""
    if data.get("NodeManagementStatus") is not None:
        import capo_backup_external.types.node_management_status

        out["node_management_status"] = (
            capo_backup_external.types.node_management_status.deserialize_json(
                data["NodeManagementStatus"]
            )
        )
    else:
        import typing

        out["node_management_status"] = typing.cast(
            "capo_backup_external.types.node_management_status.NodeManagementStatus", ""
        )
    return out
