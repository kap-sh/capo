"""Generated from Smithy shape ``com.amazonaws.s3vectors#PutVectorBucketLoggingOutput``."""

from typing_extensions import TypedDict


class PutVectorBucketLoggingOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: PutVectorBucketLoggingOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PutVectorBucketLoggingOutput:
    out: PutVectorBucketLoggingOutput = {}  # type: ignore[typeddict-item]
    return out
