"""Generated from Smithy shape ``com.amazonaws.backupexternal#DeleteApplianceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_management_status


class DeleteApplianceOutput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    appliance_management_status: "capo_backup_external.types.appliance_management_status.ApplianceManagementStatus"
    """The management status of the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteApplianceOutput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    import capo_backup_external.types.appliance_management_status

    out["ApplianceManagementStatus"] = (
        capo_backup_external.types.appliance_management_status.serialize_json(
            value["appliance_management_status"]
        )
    )
    return out


def deserialize_json(data: dict) -> DeleteApplianceOutput:
    out: DeleteApplianceOutput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("ApplianceManagementStatus") is not None:
        import capo_backup_external.types.appliance_management_status

        out["appliance_management_status"] = (
            capo_backup_external.types.appliance_management_status.deserialize_json(
                data["ApplianceManagementStatus"]
            )
        )
    else:
        import typing

        out["appliance_management_status"] = typing.cast(
            "capo_backup_external.types.appliance_management_status.ApplianceManagementStatus",
            "",
        )
    return out
