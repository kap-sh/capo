"""Generated from Smithy shape ``com.amazonaws.directoryservice#TopicStatus``."""

from typing import Literal, TypeAlias, cast

TopicStatus: TypeAlias = Literal[
    "Registered",
    "Topic not found",
    "Failed",
    "Deleted",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> TopicStatus:
    return cast(TopicStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> TopicStatus:
    return cast(TopicStatus, data)
