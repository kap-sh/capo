"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#EksCapacityMonitoringApproach``."""

from typing import Literal, TypeAlias, cast

EksCapacityMonitoringApproach: TypeAlias = Literal["sampledMaxInLast24Hours",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EksCapacityMonitoringApproach) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> EksCapacityMonitoringApproach:
    return cast(EksCapacityMonitoringApproach, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EksCapacityMonitoringApproach) -> str:
    return value


def _deserialize_cbor(data: str) -> EksCapacityMonitoringApproach:
    return cast(EksCapacityMonitoringApproach, data)
