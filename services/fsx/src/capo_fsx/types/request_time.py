"""Generated from Smithy shape ``com.amazonaws.fsx#RequestTime``."""

import datetime
from typing import TypeAlias

RequestTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> RequestTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
