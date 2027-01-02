"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetApplianceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn


class GetApplianceInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApplianceInput) -> dict:
    out: dict = {}
    return out
