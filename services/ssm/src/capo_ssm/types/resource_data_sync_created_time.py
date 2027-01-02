"""Generated from Smithy shape ``com.amazonaws.ssm#ResourceDataSyncCreatedTime``."""

import datetime
from typing import TypeAlias

ResourceDataSyncCreatedTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> ResourceDataSyncCreatedTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
