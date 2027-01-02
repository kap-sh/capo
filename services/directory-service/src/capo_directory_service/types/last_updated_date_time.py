"""Generated from Smithy shape ``com.amazonaws.directoryservice#LastUpdatedDateTime``."""

import datetime
from typing import TypeAlias

LastUpdatedDateTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LastUpdatedDateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastUpdatedDateTime) -> LastUpdatedDateTime:
    return data
