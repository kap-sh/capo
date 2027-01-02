"""Generated from Smithy shape ``com.amazonaws.marketplacecommerceanalytics#FromDate``."""

import datetime
from typing import TypeAlias

FromDate: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FromDate) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
