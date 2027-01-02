"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetResourceTargetInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.resource_target_arn


class GetResourceTargetInput(TypedDict, closed=True):
    arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn"
    """The Amazon Resource Name (ARN) of the resource target."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourceTargetInput) -> dict:
    out: dict = {}
    return out
