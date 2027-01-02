"""Generated from Smithy shape ``com.amazonaws.dynamodb#ExportEndTime``."""

import datetime
from typing import TypeAlias

ExportEndTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> ExportEndTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
