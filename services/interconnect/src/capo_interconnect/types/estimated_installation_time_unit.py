"""Generated from Smithy shape ``com.amazonaws.interconnect#EstimatedInstallationTimeUnit``."""

from typing import Literal, TypeAlias, cast

EstimatedInstallationTimeUnit: TypeAlias = Literal[
    "CALENDAR_DAYS",
    "BUSINESS_DAYS",
    "WEEKS",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> EstimatedInstallationTimeUnit:
    return cast(EstimatedInstallationTimeUnit, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> EstimatedInstallationTimeUnit:
    return cast(EstimatedInstallationTimeUnit, data)
