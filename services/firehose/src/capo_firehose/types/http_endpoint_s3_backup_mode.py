"""Generated from Smithy shape ``com.amazonaws.firehose#HttpEndpointS3BackupMode``."""

from typing import Literal, TypeAlias, cast

HttpEndpointS3BackupMode: TypeAlias = Literal[
    "FailedDataOnly",
    "AllData",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HttpEndpointS3BackupMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> HttpEndpointS3BackupMode:
    return cast(HttpEndpointS3BackupMode, data)
