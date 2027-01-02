"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#TimestampFormat``."""

import datetime
from typing import TypeAlias

TimestampFormat: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> TimestampFormat:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
