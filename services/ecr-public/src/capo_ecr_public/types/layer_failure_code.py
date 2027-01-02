"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerFailureCode``."""

from typing import Literal, TypeAlias, cast

LayerFailureCode: TypeAlias = Literal[
    "InvalidLayerDigest",
    "MissingLayerDigest",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LayerFailureCode:
    return cast(LayerFailureCode, data)
