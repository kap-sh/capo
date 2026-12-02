"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurationType``."""

from typing import Literal, TypeAlias, cast

OrganizationEnrollmentConfigurationType: TypeAlias = Literal["OrganizationRuleMode",]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationEnrollmentConfigurationType) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> OrganizationEnrollmentConfigurationType:
    return cast(OrganizationEnrollmentConfigurationType, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationEnrollmentConfigurationType) -> str:
    return value


def deserialize_cbor(data: str) -> OrganizationEnrollmentConfigurationType:
    return cast(OrganizationEnrollmentConfigurationType, data)
