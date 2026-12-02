"""Generated from Smithy shape ``com.amazonaws.backupexternal#VerifyNodesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.node_arn_list


class VerifyNodesInput(TypedDict, closed=True):
    appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn"
    """The Amazon Resource Name (ARN) of the appliance."""
    node_arns: "capo_backup_external.types.node_arn_list.NodeArnList"
    """The Amazon Resource Names (ARNs) of the appliance nodes to verify."""


# --- restJson1 ser/de ---
def serialize_json(value: VerifyNodesInput) -> dict:
    out: dict = {}
    out["ApplianceArn"] = value["appliance_arn"]
    import capo_backup_external.types.node_arn_list

    out["NodeArns"] = capo_backup_external.types.node_arn_list.serialize_json(
        value["node_arns"]
    )
    return out


def deserialize_json(data: dict) -> VerifyNodesInput:
    out: VerifyNodesInput = {}  # type: ignore[typeddict-item]
    if data.get("ApplianceArn") is not None:
        out["appliance_arn"] = data["ApplianceArn"]
    else:
        out["appliance_arn"] = ""
    if data.get("NodeArns") is not None:
        import capo_backup_external.types.node_arn_list

        out["node_arns"] = capo_backup_external.types.node_arn_list.deserialize_json(
            data["NodeArns"]
        )
    else:
        out["node_arns"] = []
    return out
