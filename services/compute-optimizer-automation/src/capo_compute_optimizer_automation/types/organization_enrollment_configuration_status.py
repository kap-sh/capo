"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurationStatus``."""

from typing import Literal, TypeAlias, cast

OrganizationEnrollmentConfigurationStatus: TypeAlias = Literal[
    "Active",
    "Inactive",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationEnrollmentConfigurationStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> OrganizationEnrollmentConfigurationStatus:
    return cast(OrganizationEnrollmentConfigurationStatus, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationEnrollmentConfigurationStatus) -> str:
    return value


def deserialize_cbor(data: str) -> OrganizationEnrollmentConfigurationStatus:
    return cast(OrganizationEnrollmentConfigurationStatus, data)
