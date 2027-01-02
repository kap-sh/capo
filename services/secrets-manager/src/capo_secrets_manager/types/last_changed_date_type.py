"""Generated from Smithy shape ``com.amazonaws.secretsmanager#LastChangedDateType``."""

import datetime
from typing import TypeAlias

LastChangedDateType: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LastChangedDateType:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
