"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListOrganizationEnrollmentConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organization_enrollment_configurations


class ListOrganizationEnrollmentConfigurationsResponse(TypedDict, closed=True):
    organization_enrollment_configurations: "capo_compute_optimizer_automation.types.organization_enrollment_configurations.OrganizationEnrollmentConfigurations"
    """<p> The organization enrollment configurations stored on each target in this page of results. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p> The token to use to retrieve the next page of results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ListOrganizationEnrollmentConfigurationsResponse:
    out: ListOrganizationEnrollmentConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationEnrollmentConfigurations") is not None:
        import capo_compute_optimizer_automation.types.organization_enrollment_configurations

        out["organization_enrollment_configurations"] = (
            capo_compute_optimizer_automation.types.organization_enrollment_configurations._deserialize_aws_json_1_0(
                data["organizationEnrollmentConfigurations"]
            )
        )
    else:
        out["organization_enrollment_configurations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListOrganizationEnrollmentConfigurationsResponse:
    out: ListOrganizationEnrollmentConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationEnrollmentConfigurations") is not None:
        import capo_compute_optimizer_automation.types.organization_enrollment_configurations

        out["organization_enrollment_configurations"] = (
            capo_compute_optimizer_automation.types.organization_enrollment_configurations._deserialize_cbor(
                data["organizationEnrollmentConfigurations"]
            )
        )
    else:
        out["organization_enrollment_configurations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
