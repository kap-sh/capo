"""Generated from Smithy shape ``com.amazonaws.backupexternal#NodeArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.node_arn

NodeArnList: TypeAlias = list["capo_backup_external.types.node_arn.NodeArn"]


# --- restJson1 ser/de ---
def serialize_json(value: NodeArnList) -> list:
    return list(value)


def deserialize_json(data: list) -> NodeArnList:
    return [item for item in data if item is not None]
