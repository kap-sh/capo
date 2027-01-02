"""Generated from Smithy shape ``com.amazonaws.glue#ConfigurationSource``."""

from typing import Literal, TypeAlias, cast

ConfigurationSource: TypeAlias = Literal[
    "catalog",
    "table",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ConfigurationSource:
    return cast(ConfigurationSource, data)
