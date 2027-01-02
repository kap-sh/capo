"""Generated from Smithy shape ``com.amazonaws.backupexternal#UpdateApplianceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_operation_mode


class UpdateApplianceOutput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    appliance_name: NotRequired["str"]
    """The name of the appliance."""
    appliance_operation_mode: NotRequired[
        "capo_backup_external.types.appliance_operation_mode.ApplianceOperationMode"
    ]
    """The operation mode of the appliance."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApplianceOutput:
    out: UpdateApplianceOutput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("ApplianceName") is not None:
        out["appliance_name"] = data["ApplianceName"]
    if data.get("ApplianceOperationMode") is not None:
        import capo_backup_external.types.appliance_operation_mode

        out["appliance_operation_mode"] = (
            capo_backup_external.types.appliance_operation_mode._deserialize_json(
                data["ApplianceOperationMode"]
            )
        )
    return out
