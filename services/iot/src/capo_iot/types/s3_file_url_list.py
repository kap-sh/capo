"""Generated from Smithy shape ``com.amazonaws.iot#S3FileUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.s3_file_url

S3FileUrlList: TypeAlias = list["capo_iot.types.s3_file_url.S3FileUrl"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> S3FileUrlList:
    return [item for item in data if item is not None]
