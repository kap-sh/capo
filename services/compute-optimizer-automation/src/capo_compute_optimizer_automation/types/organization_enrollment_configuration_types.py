"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_type

OrganizationEnrollmentConfigurationTypes: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organization_enrollment_configuration_type.OrganizationEnrollmentConfigurationType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationEnrollmentConfigurationTypes) -> list:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_type

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration_type._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEnrollmentConfigurationTypes) -> list:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration_type

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration_type._serialize_cbor(
                item
            )
        )
    return out
