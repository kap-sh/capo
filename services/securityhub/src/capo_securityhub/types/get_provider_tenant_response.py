"""Generated from Smithy shape ``com.amazonaws.securityhub#GetProviderTenantResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_arn
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.auto_deployment_status_reason
    import capo_securityhub.types.encryption_key_type
    import capo_securityhub.types.kms_key_arn
    import capo_securityhub.types.product_id
    import capo_securityhub.types.tenant_data_list
    import capo_securityhub.types.tenant_status
    import capo_securityhub.types.timestamp


class GetProviderTenantResponse(TypedDict, closed=True):
    tenant_id: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    ]
    """<p>The unique identifier of the provider tenant.</p>"""
    tenant_arn: NotRequired[
        "capo_securityhub.types.auto_deployment_resource_arn.AutoDeploymentResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the provider tenant.</p>"""
    product_id: NotRequired["capo_securityhub.types.product_id.ProductId"]
    """<p>The identifier of the Extended plan product that the tenant is for.</p>"""
    tenant_data: NotRequired["capo_securityhub.types.tenant_data_list.TenantDataList"]
    """<p>The tenant data, as a list of key-value pairs. The provider uses this information to provision your tenant.</p>"""
    encryption_key_type: NotRequired[
        "capo_securityhub.types.encryption_key_type.EncryptionKeyType"
    ]
    """<p>The type of key that Security Hub uses to encrypt the tenant data.</p>"""
    kms_encryption_key_arn: NotRequired["capo_securityhub.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the customer managed key that encrypts your tenant data. The response includes this parameter only if <code>EncryptionKeyType</code> is <code>CUSTOMER_MANAGED_KEY</code> and you call the operation from the delegated administrator account. The response to the provider doesn't include this parameter.</p>"""
    tenant_status: NotRequired["capo_securityhub.types.tenant_status.TenantStatus"]
    """<p>The status of the tenant. For the meaning of each status, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-monitor.html#securityhub-v2-extended-plan-deployment-tenant-status">Tenant statuses</a> in the <i>Security Hub User Guide</i>.</p>"""
    tenant_status_reason: NotRequired[
        "capo_securityhub.types.auto_deployment_status_reason.AutoDeploymentStatusReason"
    ]
    """<p>Describes why the tenant is in a failed status. This parameter is present when <code>TenantStatus</code> is <code>PROVIDER_PROVISIONING_FAILED</code>.</p>"""
    created_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the tenant was created.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The date and time when the tenant was last updated.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProviderTenantResponse) -> dict:
    out: dict = {}
    if "tenant_id" in value:
        out["TenantId"] = value["tenant_id"]
    if "tenant_arn" in value:
        out["TenantArn"] = value["tenant_arn"]
    if "product_id" in value:
        out["ProductId"] = value["product_id"]
    if "tenant_data" in value:
        import capo_securityhub.types.tenant_data_list

        out["TenantData"] = capo_securityhub.types.tenant_data_list.serialize_json(
            value["tenant_data"]
        )
    if "encryption_key_type" in value:
        import capo_securityhub.types.encryption_key_type

        out["EncryptionKeyType"] = (
            capo_securityhub.types.encryption_key_type.serialize_json(
                value["encryption_key_type"]
            )
        )
    if "kms_encryption_key_arn" in value:
        out["KmsEncryptionKeyArn"] = value["kms_encryption_key_arn"]
    if "tenant_status" in value:
        import capo_securityhub.types.tenant_status

        out["TenantStatus"] = capo_securityhub.types.tenant_status.serialize_json(
            value["tenant_status"]
        )
    if "tenant_status_reason" in value:
        out["TenantStatusReason"] = value["tenant_status_reason"]
    if "created_at" in value:
        import capo_securityhub.types.timestamp

        out["CreatedAt"] = capo_securityhub.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_securityhub.types.timestamp

        out["UpdatedAt"] = capo_securityhub.types.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetProviderTenantResponse:
    out: GetProviderTenantResponse = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    if data.get("TenantArn") is not None:
        out["tenant_arn"] = data["TenantArn"]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("TenantData") is not None:
        import capo_securityhub.types.tenant_data_list

        out["tenant_data"] = capo_securityhub.types.tenant_data_list.deserialize_json(
            data["TenantData"]
        )
    if data.get("EncryptionKeyType") is not None:
        import capo_securityhub.types.encryption_key_type

        out["encryption_key_type"] = (
            capo_securityhub.types.encryption_key_type.deserialize_json(
                data["EncryptionKeyType"]
            )
        )
    if data.get("KmsEncryptionKeyArn") is not None:
        out["kms_encryption_key_arn"] = data["KmsEncryptionKeyArn"]
    if data.get("TenantStatus") is not None:
        import capo_securityhub.types.tenant_status

        out["tenant_status"] = capo_securityhub.types.tenant_status.deserialize_json(
            data["TenantStatus"]
        )
    if data.get("TenantStatusReason") is not None:
        out["tenant_status_reason"] = data["TenantStatusReason"]
    if data.get("CreatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["created_at"] = capo_securityhub.types.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out


def redact_sensitive(value: GetProviderTenantResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tenant_data" in value:
        import capo_securityhub.types.tenant_data_list

        out["tenant_data"] = capo_securityhub.types.tenant_data_list.redact_sensitive(
            value["tenant_data"]
        )
    return out
