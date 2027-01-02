"""Generated from Smithy shape ``com.amazonaws.directoryservice#LaunchTime``."""

import datetime
from typing import TypeAlias

LaunchTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LaunchTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LaunchTime) -> LaunchTime:
    return data
