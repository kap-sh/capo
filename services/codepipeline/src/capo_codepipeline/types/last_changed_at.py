"""Generated from Smithy shape ``com.amazonaws.codepipeline#LastChangedAt``."""

import datetime
from typing import TypeAlias

LastChangedAt: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LastChangedAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastChangedAt) -> LastChangedAt:
    return data
