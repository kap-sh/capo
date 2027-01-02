"""Generated from Smithy shape ``com.amazonaws.glue#CreatedAt``."""

import datetime
from typing import TypeAlias

CreatedAt: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> CreatedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
