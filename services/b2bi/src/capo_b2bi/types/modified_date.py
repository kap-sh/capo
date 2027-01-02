"""Generated from Smithy shape ``com.amazonaws.b2bi#ModifiedDate``."""

import datetime
from typing import TypeAlias

ModifiedDate: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ModifiedDate:
    return datetime.datetime.fromisoformat(data.replace("Z", "+00:00"))
