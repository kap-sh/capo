"""Generated from Smithy shape ``com.amazonaws.glue#PostLineageEventResponse``."""

from typing_extensions import TypedDict


class PostLineageEventResponse(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PostLineageEventResponse) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> PostLineageEventResponse:
    out: PostLineageEventResponse = {}  # type: ignore[typeddict-item]
    return out
