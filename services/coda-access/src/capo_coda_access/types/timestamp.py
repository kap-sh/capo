"""Generated from Smithy shape ``com.amazonaws.codaaccess#Timestamp``."""

import datetime
from typing import TypeAlias

"""<p>A date and time.</p>"""
Timestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> Timestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
