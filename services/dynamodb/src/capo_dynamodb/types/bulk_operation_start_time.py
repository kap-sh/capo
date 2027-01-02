"""Generated from Smithy shape ``com.amazonaws.dynamodb#BulkOperationStartTime``."""

import datetime
from typing import TypeAlias

BulkOperationStartTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> BulkOperationStartTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)
