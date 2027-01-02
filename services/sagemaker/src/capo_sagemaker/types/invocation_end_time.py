"""Generated from Smithy shape ``com.amazonaws.sagemaker#InvocationEndTime``."""

import datetime
from typing import TypeAlias

InvocationEndTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> InvocationEndTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
