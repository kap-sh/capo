"""Generated from Smithy shape ``com.amazonaws.dynamodb#BackupCreationDateTime``."""

import datetime
from typing import TypeAlias

BackupCreationDateTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> BackupCreationDateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
