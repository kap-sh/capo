"""Generated from Smithy shape ``com.amazonaws.codecommit#CreationDate``."""

import datetime
from typing import TypeAlias

CreationDate: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> CreationDate:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
