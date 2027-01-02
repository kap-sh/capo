"""Generated from Smithy shape ``com.amazonaws.networkfirewall#LogDestinationType``."""

from typing import Literal, TypeAlias, cast

LogDestinationType: TypeAlias = Literal[
    "S3",
    "CloudWatchLogs",
    "KinesisDataFirehose",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LogDestinationType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> LogDestinationType:
    return cast(LogDestinationType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LogDestinationType) -> str:
    return value


def _deserialize_cbor(data: str) -> LogDestinationType:
    return cast(LogDestinationType, data)
