"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurationType``."""

from typing import Literal, TypeAlias

OrganizationEnrollmentConfigurationType: TypeAlias = Literal["OrganizationRuleMode",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationEnrollmentConfigurationType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEnrollmentConfigurationType) -> str:
    return value
