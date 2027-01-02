"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ConfigurationEventTime``."""

import datetime
from typing import TypeAlias

ConfigurationEventTime: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> ConfigurationEventTime:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: ConfigurationEventTime) -> ConfigurationEventTime:
    return data
