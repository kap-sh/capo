"""Generated from Smithy shape ``com.amazonaws.backupexternal#GetNodeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.node_arn


class GetNodeInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    node_arn: "capo_backup_external.types.node_arn.NodeArn"
    """The Amazon Resource Name (ARN) of the appliance node."""


# --- restJson1 ser/de ---
def serialize_json(value: GetNodeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetNodeInput:
    out: GetNodeInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("NodeArn") is not None:
        out["node_arn"] = data["NodeArn"]
    else:
        out["node_arn"] = ""
    return out
