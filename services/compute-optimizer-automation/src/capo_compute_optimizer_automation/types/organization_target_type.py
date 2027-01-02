"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationTargetType``."""

from typing import Literal, TypeAlias, cast

OrganizationTargetType: TypeAlias = Literal[
    "Account",
    "OrganizationalUnit",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationTargetType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> OrganizationTargetType:
    return cast(OrganizationTargetType, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationTargetType) -> str:
    return value


def _deserialize_cbor(data: str) -> OrganizationTargetType:
    return cast(OrganizationTargetType, data)
