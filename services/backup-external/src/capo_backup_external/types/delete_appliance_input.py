"""Generated from Smithy shape ``com.amazonaws.backupexternal#DeleteApplianceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn


class DeleteApplianceInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    force: NotRequired["bool"]
    """Specifies whether to delete the appliance without waiting for the appliance to confirm the deletion. You can force deletion only when the appliance management status is `DISCONNECTED` or `DELETE_FAILED`."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteApplianceInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteApplianceInput:
    out: DeleteApplianceInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("Force") is not None:
        out["force"] = data["Force"]
    return out
