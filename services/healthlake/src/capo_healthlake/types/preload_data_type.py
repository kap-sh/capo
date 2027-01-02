"""Generated from Smithy shape ``com.amazonaws.healthlake#PreloadDataType``."""

from typing import Literal, TypeAlias, cast

"""The type of preloaded data."""
PreloadDataType: TypeAlias = Literal["SYNTHEA",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PreloadDataType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> PreloadDataType:
    return cast(PreloadDataType, data)
