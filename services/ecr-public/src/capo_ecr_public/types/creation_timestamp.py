"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CreationTimestamp``."""

import datetime
from typing import TypeAlias

CreationTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> CreationTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
