"""Generated from Smithy shape ``com.amazonaws.codedeploy#Time``."""

import datetime
from typing import TypeAlias

Time: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> Time:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: Time) -> Time:
    return data
