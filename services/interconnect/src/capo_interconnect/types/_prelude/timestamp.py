"""Generated from Smithy prelude shape ``smithy.api#Timestamp``."""

import datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> datetime.datetime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: datetime.datetime) -> datetime.datetime:
    return data
