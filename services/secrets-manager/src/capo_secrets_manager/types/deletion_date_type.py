"""Generated from Smithy shape ``com.amazonaws.secretsmanager#DeletionDateType``."""

import datetime
from typing import TypeAlias

DeletionDateType: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> DeletionDateType:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
