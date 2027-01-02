"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductListings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string

ProductListings: TypeAlias = list["capo_sagemaker.types.string.String"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProductListings:
    return [item for item in data if item is not None]
