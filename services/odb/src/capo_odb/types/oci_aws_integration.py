"""Generated from Smithy shape ``com.amazonaws.odb#OciAwsIntegration``."""

from typing import Literal, TypeAlias, cast

OciAwsIntegration: TypeAlias = Literal[
    "KmsTde",
    "SecretsManager",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> OciAwsIntegration:
    return cast(OciAwsIntegration, data)
