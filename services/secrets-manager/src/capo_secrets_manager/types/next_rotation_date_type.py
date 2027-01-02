"""Generated from Smithy shape ``com.amazonaws.secretsmanager#NextRotationDateType``."""

import datetime
from typing import TypeAlias

NextRotationDateType: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> NextRotationDateType:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
