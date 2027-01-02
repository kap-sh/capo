"""Generated from Smithy shape ``com.amazonaws.sagemaker#EndpointConfigSortKey``."""

from typing import Literal, TypeAlias

EndpointConfigSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointConfigSortKey) -> str:
    return value
