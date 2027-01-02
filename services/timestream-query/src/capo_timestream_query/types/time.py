"""Generated from Smithy shape ``com.amazonaws.timestreamquery#Time``."""

import datetime
from typing import TypeAlias

Time: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Time) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()


def _deserialize_aws_json_1_0(data: float) -> Time:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
