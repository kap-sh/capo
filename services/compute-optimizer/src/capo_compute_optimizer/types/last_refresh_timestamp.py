"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LastRefreshTimestamp``."""

import datetime
from typing import TypeAlias

LastRefreshTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> LastRefreshTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastRefreshTimestamp) -> LastRefreshTimestamp:
    return data
