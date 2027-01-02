"""Generated from Smithy shape ``com.amazonaws.secretsmanager#LastRotatedDateType``."""

import datetime
from typing import TypeAlias

LastRotatedDateType: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LastRotatedDateType:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
