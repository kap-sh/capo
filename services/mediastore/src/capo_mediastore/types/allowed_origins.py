"""Generated from Smithy shape ``com.amazonaws.mediastore#AllowedOrigins``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediastore.types.origin

AllowedOrigins: TypeAlias = list["capo_mediastore.types.origin.Origin"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedOrigins) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AllowedOrigins:
    return [item for item in data if item is not None]
