"""Generated from Smithy shape ``com.amazonaws.servicecatalog#LastSuccessfulSyncTime``."""

import datetime
from typing import TypeAlias

LastSuccessfulSyncTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: float) -> LastSuccessfulSyncTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: LastSuccessfulSyncTime) -> LastSuccessfulSyncTime:
    return data
