"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerAvailability``."""

from typing import Literal, TypeAlias, cast

LayerAvailability: TypeAlias = Literal[
    "AVAILABLE",
    "UNAVAILABLE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LayerAvailability:
    return cast(LayerAvailability, data)
