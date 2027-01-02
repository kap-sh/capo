"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceCatalogSortOrder``."""

from typing import Literal, TypeAlias

ResourceCatalogSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceCatalogSortOrder) -> str:
    return value
