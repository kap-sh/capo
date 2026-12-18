"""Generated from Smithy shape ``com.amazonaws.backupexternal#StartResourceProviderAgentUpgradeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_arn


class StartResourceProviderAgentUpgradeInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource provider."""


# --- restJson1 ser/de ---
def serialize_json(value: StartResourceProviderAgentUpgradeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StartResourceProviderAgentUpgradeInput:
    out: StartResourceProviderAgentUpgradeInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    return out
