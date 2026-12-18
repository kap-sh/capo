"""Generated from Smithy shape ``com.amazonaws.backupexternal#DeleteResourceTargetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_arn


class DeleteResourceTargetInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn"
    """The Amazon Resource Name (ARN) of the resource target."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResourceTargetInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResourceTargetInput:
    out: DeleteResourceTargetInput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    return out
