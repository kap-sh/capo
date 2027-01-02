"""Generated from Smithy shape ``com.amazonaws.networkfirewall#FlowRequestTimestamp``."""

import datetime
from typing import TypeAlias

FlowRequestTimestamp: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> FlowRequestTimestamp:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: FlowRequestTimestamp) -> FlowRequestTimestamp:
    return data
