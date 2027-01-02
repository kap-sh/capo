"""Generated from Smithy shape ``com.amazonaws.kinesis#FirstReceiveTimestamp``."""

import datetime
from typing import TypeAlias

FirstReceiveTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> FirstReceiveTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
