"""Generated from Smithy shape ``com.amazonaws.redshift#NodeConfigurationOptionsFilterName``."""

from typing import Literal, TypeAlias

NodeConfigurationOptionsFilterName: TypeAlias = Literal[
    "NodeType",
    "NumberOfNodes",
    "EstimatedDiskUtilizationPercent",
    "Mode",
]


# --- awsQuery ser/de ---
def to_query_text(value: NodeConfigurationOptionsFilterName) -> str:
    return value


def serialize_query(
    value: NodeConfigurationOptionsFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
