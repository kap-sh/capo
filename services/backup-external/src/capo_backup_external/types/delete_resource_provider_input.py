"""Generated from Smithy shape ``com.amazonaws.backupexternal#DeleteResourceProviderInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_provider_arn


class DeleteResourceProviderInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
    """The Amazon Resource Name (ARN) of the resource provider."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResourceProviderInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResourceProviderInput:
    out: DeleteResourceProviderInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    return out
