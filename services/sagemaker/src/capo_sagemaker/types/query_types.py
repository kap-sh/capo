"""Generated from Smithy shape ``com.amazonaws.sagemaker#QueryTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string40

QueryTypes: TypeAlias = list["capo_sagemaker.types.string40.String40"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueryTypes) -> list:
    return list(value)
