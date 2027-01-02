"""Generated from Smithy shape ``com.amazonaws.directconnect#RouteInstalledAt``."""

import datetime
from typing import TypeAlias

RouteInstalledAt: TypeAlias = datetime.datetime


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: float) -> RouteInstalledAt:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: RouteInstalledAt) -> RouteInstalledAt:
    return data
