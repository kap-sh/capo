"""Generated from Smithy shape ``com.amazonaws.odb#GetOciOnboardingStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.oci_iam_role_list
    import capo_odb.types.oci_identity_domain
    import capo_odb.types.oci_onboarding_status
    import capo_odb.types.subscription_errors


class GetOciOnboardingStatusOutput(TypedDict, closed=True):
    status: NotRequired["capo_odb.types.oci_onboarding_status.OciOnboardingStatus"]
    existing_tenancy_activation_link: NotRequired["str"]
    """<p>The existing OCI tenancy activation link for your Amazon Web Services account.</p>"""
    new_tenancy_activation_link: NotRequired["str"]
    """<p>A new OCI tenancy activation link for your Amazon Web Services account.</p>"""
    oci_identity_domain: NotRequired[
        "capo_odb.types.oci_identity_domain.OciIdentityDomain"
    ]
    """<p>The Oracle Cloud Infrastructure (OCI) identity domain information in the onboarding status response.</p>"""
    autonomous_database_oci_integration_iam_roles: NotRequired[
        "capo_odb.types.oci_iam_role_list.OciIamRoleList"
    ]
    """<p>The list of Amazon Web Services Identity and Access Management (IAM) service roles used for Autonomous Database integration with Oracle Cloud Infrastructure (OCI).</p>"""
    linked_oci_tenancy_id: NotRequired["str"]
    """<p>The unique identifier of the Oracle Cloud Infrastructure (OCI) tenancy that is linked to your Amazon Web Services account.</p>"""
    linked_oci_compartment_id: NotRequired["str"]
    """<p>The unique identifier of the Oracle Cloud Infrastructure (OCI) compartment that is linked to your Amazon Web Services account.</p>"""
    subscription_errors: NotRequired[
        "capo_odb.types.subscription_errors.SubscriptionErrors"
    ]
    """<p>The list of errors that occurred during the subscription process for your Amazon Web Services account, if any.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetOciOnboardingStatusOutput:
    out: GetOciOnboardingStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_odb.types.oci_onboarding_status

        out["status"] = capo_odb.types.oci_onboarding_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("existingTenancyActivationLink") is not None:
        out["existing_tenancy_activation_link"] = data["existingTenancyActivationLink"]
    if data.get("newTenancyActivationLink") is not None:
        out["new_tenancy_activation_link"] = data["newTenancyActivationLink"]
    if data.get("ociIdentityDomain") is not None:
        import capo_odb.types.oci_identity_domain

        out["oci_identity_domain"] = (
            capo_odb.types.oci_identity_domain._deserialize_aws_json_1_0(
                data["ociIdentityDomain"]
            )
        )
    if data.get("autonomousDatabaseOciIntegrationIamRoles") is not None:
        import capo_odb.types.oci_iam_role_list

        out["autonomous_database_oci_integration_iam_roles"] = (
            capo_odb.types.oci_iam_role_list._deserialize_aws_json_1_0(
                data["autonomousDatabaseOciIntegrationIamRoles"]
            )
        )
    if data.get("linkedOciTenancyId") is not None:
        out["linked_oci_tenancy_id"] = data["linkedOciTenancyId"]
    if data.get("linkedOciCompartmentId") is not None:
        out["linked_oci_compartment_id"] = data["linkedOciCompartmentId"]
    if data.get("subscriptionErrors") is not None:
        import capo_odb.types.subscription_errors

        out["subscription_errors"] = (
            capo_odb.types.subscription_errors._deserialize_aws_json_1_0(
                data["subscriptionErrors"]
            )
        )
    return out
