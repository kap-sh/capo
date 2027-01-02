"""Generated from Smithy shape ``com.amazonaws.ecs#ClusterField``."""

from typing import Literal, TypeAlias

ClusterField: TypeAlias = Literal[
    "ATTACHMENTS",
    "CONFIGURATIONS",
    "SETTINGS",
    "STATISTICS",
    "TAGS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterField) -> str:
    return value
