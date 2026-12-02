"""Generated from Smithy shape ``com.amazonaws.backupexternal#DeleteNodeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.node_arn


class DeleteNodeInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    node_arn: "capo_backup_external.types.node_arn.NodeArn"
    """The Amazon Resource Name (ARN) of the appliance node."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNodeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNodeInput:
    out: DeleteNodeInput = {}  # type: ignore[typeddict-item]
    return out
