"""Generated from Smithy shape ``com.amazonaws.configservice#Provider``."""

from typing import Literal, TypeAlias, cast

Provider: TypeAlias = Literal[
    "AZURE",
    "GCP",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> Provider:
    return cast(Provider, data)
