"""Generated from Smithy shape ``com.amazonaws.invoicing#AsOfTimestamp``."""

import datetime
from typing import TypeAlias

AsOfTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AsOfTimestamp) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
