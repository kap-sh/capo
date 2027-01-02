"""Generated from Smithy shape ``com.amazonaws.directoryservice#LastUpdateDateTime``."""

import datetime
from typing import TypeAlias

LastUpdateDateTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LastUpdateDateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastUpdateDateTime) -> LastUpdateDateTime:
    return data
