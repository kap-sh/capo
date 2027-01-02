"""Generated from Smithy shape ``com.amazonaws.codestarconnections#Timestamp``."""

import datetime
from typing import TypeAlias

Timestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
