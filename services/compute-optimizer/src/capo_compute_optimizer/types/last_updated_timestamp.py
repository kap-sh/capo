"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#LastUpdatedTimestamp``."""

import datetime
from typing import TypeAlias

LastUpdatedTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> LastUpdatedTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastUpdatedTimestamp) -> LastUpdatedTimestamp:
    return data
