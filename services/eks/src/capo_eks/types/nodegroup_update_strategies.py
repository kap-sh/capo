"""Generated from Smithy shape ``com.amazonaws.eks#NodegroupUpdateStrategies``."""

from typing import Literal, TypeAlias, cast

NodegroupUpdateStrategies: TypeAlias = Literal[
    "DEFAULT",
    "MINIMAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NodegroupUpdateStrategies) -> str:
    return value


def _deserialize_json(data: str) -> NodegroupUpdateStrategies:
    return cast(NodegroupUpdateStrategies, data)
