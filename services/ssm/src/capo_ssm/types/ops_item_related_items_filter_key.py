"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemRelatedItemsFilterKey``."""

from typing import Literal, TypeAlias

OpsItemRelatedItemsFilterKey: TypeAlias = Literal[
    "ResourceType",
    "AssociationId",
    "ResourceUri",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemRelatedItemsFilterKey) -> str:
    return value
