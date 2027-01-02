"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

OrganizationEnrollmentConfigurations: TypeAlias = list[
    "capo_compute_optimizer_automation.types.organization_enrollment_configuration.OrganizationEnrollmentConfiguration"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OrganizationEnrollmentConfigurations:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: OrganizationEnrollmentConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OrganizationEnrollmentConfigurations:
    import capo_compute_optimizer_automation.types.organization_enrollment_configuration

    out: OrganizationEnrollmentConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.organization_enrollment_configuration._deserialize_cbor(
                item
            )
        )
    return out
