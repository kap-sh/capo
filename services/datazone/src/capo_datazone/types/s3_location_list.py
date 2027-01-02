"""Generated from Smithy shape ``com.amazonaws.datazone#S3LocationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.s3_location

S3LocationList: TypeAlias = list["capo_datazone.types.s3_location.S3Location"]


# --- restJson1 ser/de ---
def _serialize_json(value: S3LocationList) -> list:
    return list(value)


def _deserialize_json(data: list) -> S3LocationList:
    return [item for item in data if item is not None]
