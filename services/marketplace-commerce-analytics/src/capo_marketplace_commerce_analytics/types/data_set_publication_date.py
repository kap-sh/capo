"""Generated from Smithy shape ``com.amazonaws.marketplacecommerceanalytics#DataSetPublicationDate``."""

import datetime
from typing import TypeAlias

DataSetPublicationDate: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataSetPublicationDate) -> float:
    value = (
        value.astimezone(datetime.timezone.utc)
        if value.tzinfo
        else value.replace(tzinfo=datetime.timezone.utc)
    )
    return value.timestamp()
