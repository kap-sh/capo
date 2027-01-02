"""Generated from Smithy shape ``com.amazonaws.fsx#ExpiryTime``."""

import datetime
from typing import TypeAlias

ExpiryTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExpiryTime) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_aws_json_1_1(data: float) -> ExpiryTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
