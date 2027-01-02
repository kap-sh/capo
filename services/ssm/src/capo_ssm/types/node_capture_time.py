"""Generated from Smithy shape ``com.amazonaws.ssm#NodeCaptureTime``."""

import datetime
from typing import TypeAlias

NodeCaptureTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> NodeCaptureTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
