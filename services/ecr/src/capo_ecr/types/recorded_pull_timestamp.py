"""Generated from Smithy shape ``com.amazonaws.ecr#RecordedPullTimestamp``."""

import datetime
from typing import TypeAlias

RecordedPullTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> RecordedPullTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
