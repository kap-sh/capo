"""Generated from Smithy shape ``com.amazonaws.directoryservice#AddedDateTime``."""

import datetime
from typing import TypeAlias

AddedDateTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> AddedDateTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: AddedDateTime) -> AddedDateTime:
    return data
