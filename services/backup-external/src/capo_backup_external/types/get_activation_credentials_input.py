"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetActivationCredentialsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn


class GetActivationCredentialsInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""


# --- restJson1 ser/de ---
def serialize_json(value: GetActivationCredentialsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetActivationCredentialsInput:
    out: GetActivationCredentialsInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    return out
