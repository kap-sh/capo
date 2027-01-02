"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ConcatenationSinkType``."""

from typing import Literal, TypeAlias, cast

ConcatenationSinkType: TypeAlias = Literal["S3Bucket",]


# --- restJson1 ser/de ---
def _serialize_json(value: ConcatenationSinkType) -> str:
    return value


def _deserialize_json(data: str) -> ConcatenationSinkType:
    return cast(ConcatenationSinkType, data)
