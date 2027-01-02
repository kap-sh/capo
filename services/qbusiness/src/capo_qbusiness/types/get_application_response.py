"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetApplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_arn
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.application_name
    import capo_qbusiness.types.application_status
    import capo_qbusiness.types.applied_attachments_configuration
    import capo_qbusiness.types.auto_subscription_configuration
    import capo_qbusiness.types.client_ids_for_oidc
    import capo_qbusiness.types.description
    import capo_qbusiness.types.encryption_configuration
    import capo_qbusiness.types.error_detail
    import capo_qbusiness.types.iam_identity_provider_arn
    import capo_qbusiness.types.idc_application_arn
    import capo_qbusiness.types.identity_type
    import capo_qbusiness.types.personalization_configuration
    import capo_qbusiness.types.q_apps_configuration
    import capo_qbusiness.types.quick_sight_configuration
    import capo_qbusiness.types.role_arn
    import capo_qbusiness.types.timestamp


class GetApplicationResponse(TypedDict, closed=True):
    display_name: NotRequired["capo_qbusiness.types.application_name.ApplicationName"]
    """<p>The name of the Amazon Q Business application.</p>"""
    application_id: NotRequired["capo_qbusiness.types.application_id.ApplicationId"]
    """<p>The identifier of the Amazon Q Business application.</p>"""
    application_arn: NotRequired["capo_qbusiness.types.application_arn.ApplicationArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Q Business application.</p>"""
    identity_type: NotRequired["capo_qbusiness.types.identity_type.IdentityType"]
    """<p>The authentication type being used by a Amazon Q Business application.</p>"""
    iam_identity_provider_arn: NotRequired[
        "capo_qbusiness.types.iam_identity_provider_arn.IAMIdentityProviderArn"
    ]
    """<p>The Amazon Resource Name (ARN) of an identity provider being used by an Amazon Q Business application.</p>"""
    identity_center_application_arn: NotRequired[
        "capo_qbusiness.types.idc_application_arn.IdcApplicationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the AWS IAM Identity Center instance attached to your Amazon Q Business application.</p>"""
    role_arn: NotRequired["capo_qbusiness.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM with permissions to access your CloudWatch logs and metrics.</p>"""
    status: NotRequired["capo_qbusiness.types.application_status.ApplicationStatus"]
    """<p>The status of the Amazon Q Business application.</p>"""
    description: NotRequired["capo_qbusiness.types.description.Description"]
    """<p>A description for the Amazon Q Business application.</p>"""
    encryption_configuration: NotRequired[
        "capo_qbusiness.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The identifier of the Amazon Web Services KMS key that is used to encrypt your data. Amazon Q Business doesn't support asymmetric keys.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was last updated.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was last updated.</p>"""
    error: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>If the <code>Status</code> field is set to <code>ERROR</code>, the <code>ErrorMessage</code> field contains a description of the error that caused the synchronization to fail.</p>"""
    attachments_configuration: NotRequired[
        "capo_qbusiness.types.applied_attachments_configuration.AppliedAttachmentsConfiguration"
    ]
    """<p>Settings for whether end users can upload files directly during chat.</p>"""
    q_apps_configuration: NotRequired[
        "capo_qbusiness.types.q_apps_configuration.QAppsConfiguration"
    ]
    """<p>Settings for whether end users can create and use Amazon Q Apps in the web experience.</p>"""
    personalization_configuration: NotRequired[
        "capo_qbusiness.types.personalization_configuration.PersonalizationConfiguration"
    ]
    """<p>Configuration information about chat response personalization. For more information, see <a href="https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/personalizing-chat-responses.html">Personalizing chat responses</a>.</p>"""
    auto_subscription_configuration: NotRequired[
        "capo_qbusiness.types.auto_subscription_configuration.AutoSubscriptionConfiguration"
    ]
    """<p>Settings for auto-subscription behavior for this application. This is only applicable to SAML and OIDC applications.</p>"""
    client_ids_for_oidc: NotRequired[
        "capo_qbusiness.types.client_ids_for_oidc.ClientIdsForOIDC"
    ]
    """<p>The OIDC client ID for a Amazon Q Business application.</p>"""
    quick_sight_configuration: NotRequired[
        "capo_qbusiness.types.quick_sight_configuration.QuickSightConfiguration"
    ]
    """<p>The Amazon Quick Suite authentication configuration for the Amazon Q Business application.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationResponse:
    out: GetApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    if data.get("applicationArn") is not None:
        out["application_arn"] = data["applicationArn"]
    if data.get("identityType") is not None:
        import capo_qbusiness.types.identity_type

        out["identity_type"] = capo_qbusiness.types.identity_type._deserialize_json(
            data["identityType"]
        )
    if data.get("iamIdentityProviderArn") is not None:
        out["iam_identity_provider_arn"] = data["iamIdentityProviderArn"]
    if data.get("identityCenterApplicationArn") is not None:
        out["identity_center_application_arn"] = data["identityCenterApplicationArn"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("status") is not None:
        import capo_qbusiness.types.application_status

        out["status"] = capo_qbusiness.types.application_status._deserialize_json(
            data["status"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("encryptionConfiguration") is not None:
        import capo_qbusiness.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_qbusiness.types.encryption_configuration._deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("error") is not None:
        import capo_qbusiness.types.error_detail

        out["error"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["error"]
        )
    if data.get("attachmentsConfiguration") is not None:
        import capo_qbusiness.types.applied_attachments_configuration

        out["attachments_configuration"] = (
            capo_qbusiness.types.applied_attachments_configuration._deserialize_json(
                data["attachmentsConfiguration"]
            )
        )
    if data.get("qAppsConfiguration") is not None:
        import capo_qbusiness.types.q_apps_configuration

        out["q_apps_configuration"] = (
            capo_qbusiness.types.q_apps_configuration._deserialize_json(
                data["qAppsConfiguration"]
            )
        )
    if data.get("personalizationConfiguration") is not None:
        import capo_qbusiness.types.personalization_configuration

        out["personalization_configuration"] = (
            capo_qbusiness.types.personalization_configuration._deserialize_json(
                data["personalizationConfiguration"]
            )
        )
    if data.get("autoSubscriptionConfiguration") is not None:
        import capo_qbusiness.types.auto_subscription_configuration

        out["auto_subscription_configuration"] = (
            capo_qbusiness.types.auto_subscription_configuration._deserialize_json(
                data["autoSubscriptionConfiguration"]
            )
        )
    if data.get("clientIdsForOIDC") is not None:
        import capo_qbusiness.types.client_ids_for_oidc

        out["client_ids_for_oidc"] = (
            capo_qbusiness.types.client_ids_for_oidc._deserialize_json(
                data["clientIdsForOIDC"]
            )
        )
    if data.get("quickSightConfiguration") is not None:
        import capo_qbusiness.types.quick_sight_configuration

        out["quick_sight_configuration"] = (
            capo_qbusiness.types.quick_sight_configuration._deserialize_json(
                data["quickSightConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: GetApplicationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "encryption_configuration" in value:
        import capo_qbusiness.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_qbusiness.types.encryption_configuration._redact_sensitive(
                value["encryption_configuration"]
            )
        )
    return out
