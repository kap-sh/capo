"""Generated from Smithy shape ``com.amazonaws.dynamodb#ExportStartTime``."""

import datetime
from typing import TypeAlias

ExportStartTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> ExportStartTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
