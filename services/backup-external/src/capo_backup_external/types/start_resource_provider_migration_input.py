"""Generated from Smithy shape ``com.amazonaws.backupexternal#StartResourceProviderMigrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.resource_provider_arn


class StartResourceProviderMigrationInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource provider."""
    destination_appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance to which the resource provider is migrated."""


# --- restJson1 ser/de ---
def serialize_json(value: StartResourceProviderMigrationInput) -> dict:
    out: dict = {}
    out["DestinationApplianceArn"] = value["destination_appliance_arn"]
    return out


def deserialize_json(data: dict) -> StartResourceProviderMigrationInput:
    out: StartResourceProviderMigrationInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("DestinationApplianceArn") is not None:
        out["destination_appliance_arn"] = data["DestinationApplianceArn"]
    else:
        out["destination_appliance_arn"] = ""
    return out
