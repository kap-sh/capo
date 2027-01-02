"""Generated from Smithy shape ``com.amazonaws.servicecatalog#UpdatedTime``."""

import datetime
from typing import TypeAlias

UpdatedTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> UpdatedTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: UpdatedTime) -> UpdatedTime:
    return data
