"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ReportTime``."""

import datetime
from typing import TypeAlias

ReportTime: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> ReportTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: ReportTime) -> ReportTime:
    return data
