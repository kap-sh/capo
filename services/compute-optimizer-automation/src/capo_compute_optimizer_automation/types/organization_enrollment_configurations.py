"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

OrganizationEnrollmentConfigurations: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organization_enrollment_configuration.OrganizationEnrollmentConfiguration"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationEnrollmentConfigurations) -> list:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> OrganizationEnrollmentConfigurations:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: OrganizationEnrollmentConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationEnrollmentConfigurations) -> list:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> OrganizationEnrollmentConfigurations:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: OrganizationEnrollmentConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration.deserialize_cbor(
                item
            )
        )
    return out
