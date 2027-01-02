"""Generated from Smithy shape ``com.amazonaws.sagemaker#EfaEnis``."""

from typing import TypeAlias

EfaEnis: TypeAlias = list["str"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EfaEnis:
    return [item for item in data if item is not None]
