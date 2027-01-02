"""Generated from Smithy shape ``com.amazonaws.securityhub#Partition``."""

from typing import Literal, TypeAlias, cast

Partition: TypeAlias = Literal[
    "aws",
    "aws-cn",
    "aws-us-gov",
    "aws-us-iso",
    "aws-us-iso-b",
    "AzureCloud",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Partition) -> str:
    return value


def _deserialize_json(data: str) -> Partition:
    return cast(Partition, data)
