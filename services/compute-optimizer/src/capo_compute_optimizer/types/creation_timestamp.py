"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#CreationTimestamp``."""

import datetime
from typing import TypeAlias

CreationTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> CreationTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: CreationTimestamp) -> CreationTimestamp:
    return data
