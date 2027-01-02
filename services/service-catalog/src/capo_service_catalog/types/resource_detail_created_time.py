"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ResourceDetailCreatedTime``."""

import datetime
from typing import TypeAlias

ResourceDetailCreatedTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> ResourceDetailCreatedTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: ResourceDetailCreatedTime) -> ResourceDetailCreatedTime:
    return data
