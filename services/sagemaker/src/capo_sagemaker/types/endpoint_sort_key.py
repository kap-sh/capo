"""Generated from Smithy shape ``com.amazonaws.sagemaker#EndpointSortKey``."""

from typing import Literal, TypeAlias

EndpointSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EndpointSortKey) -> str:
    return value
