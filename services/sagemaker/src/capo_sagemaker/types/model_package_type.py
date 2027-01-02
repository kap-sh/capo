"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageType``."""

from typing import Literal, TypeAlias

ModelPackageType: TypeAlias = Literal[
    "Versioned",
    "Unversioned",
    "Both",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelPackageType) -> str:
    return value
