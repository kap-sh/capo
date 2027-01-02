"""Generated from Smithy shape ``com.amazonaws.applicationinsights#LineTime``."""

import datetime
from typing import TypeAlias

LineTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> LineTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LineTime) -> LineTime:
    return data
