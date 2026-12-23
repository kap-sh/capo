"""Generated from Smithy shape ``com.amazonaws.securityhub#CreateProviderTenantRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.client_token
    import capo_securityhub.types.encryption_key_type
    import capo_securityhub.types.kms_encryption_key_id
    import capo_securityhub.types.product_id
    import capo_securityhub.types.tag_map
    import capo_securityhub.types.tenant_data_list


class CreateProviderTenantRequest(TypedDict, closed=True):
    product_id: NotRequired["capo_securityhub.types.product_id.ProductId"]
    """<p>The identifier of the Extended plan product. Your account must be subscribed to the product.</p>"""
    tenant_data: NotRequired["capo_securityhub.types.tenant_data_list.TenantDataList"]
    """<p>The provider sign-up information, as a list of key-value pairs. The product sets the keys that it requires and the format of each value. You can specify up to 20 items. You can't change the tenant data after you create the tenant. For the keys that each product requires, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-setup.html#securityhub-v2-extended-plan-deployment-prereqs-provider-keys">Tenant data and deployment parameters</a> in the <i>Security Hub User Guide</i>.</p>"""
    kms_encryption_key_id: NotRequired[
        "capo_securityhub.types.kms_encryption_key_id.KmsEncryptionKeyId"
    ]
    """<p>The customer managed key in Key Management Service (KMS) that Security Hub uses to encrypt the tenant data. Specify one of the following:</p> <ul> <li> <p>The key ID, for example <code>1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The key ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The alias name, for example <code>alias/ExampleAlias</code> </p> </li> <li> <p>The alias ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:alias/ExampleAlias</code> </p> </li> </ul> <p>The key must be in the same Amazon Web Services Region where you call the operation. It must be an enabled symmetric encryption key (<code>SYMMETRIC_DEFAULT</code>) with the key usage <code>ENCRYPT_DECRYPT</code>. If you specify this parameter, you must also specify <code>TenantData</code>. For more information, see <a href="https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-v2-extended-plan-deployment-key-policy.html#securityhub-v2-extended-plan-deployment-key-policy-requirements">Key requirements</a> in the <i>Security Hub User Guide</i>.</p>"""
    encryption_key_type: NotRequired[
        "capo_securityhub.types.encryption_key_type.EncryptionKeyType"
    ]
    """<p>The type of key that Security Hub uses to encrypt the tenant data. If you specify <code>CUSTOMER_MANAGED_KEY</code>, you must also specify <code>KmsEncryptionKeyId</code>. If you specify <code>AWS_OWNED_KEY</code>, don't specify <code>KmsEncryptionKeyId</code>.</p> <p>If you don't specify this parameter and you specify <code>KmsEncryptionKeyId</code>, Security Hub uses <code>CUSTOMER_MANAGED_KEY</code>. If you specify neither parameter, Security Hub uses <code>AWS_OWNED_KEY</code>.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""
    tags: NotRequired["capo_securityhub.types.tag_map.TagMap"]
    """<p>The tags to add to the provider tenant.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateProviderTenantRequest) -> dict:
    out: dict = {}
    if "product_id" in value:
        out["ProductId"] = value["product_id"]
    if "tenant_data" in value:
        import capo_securityhub.types.tenant_data_list

        out["TenantData"] = capo_securityhub.types.tenant_data_list.serialize_json(
            value["tenant_data"]
        )
    if "kms_encryption_key_id" in value:
        out["KmsEncryptionKeyId"] = value["kms_encryption_key_id"]
    if "encryption_key_type" in value:
        import capo_securityhub.types.encryption_key_type

        out["EncryptionKeyType"] = (
            capo_securityhub.types.encryption_key_type.serialize_json(
                value["encryption_key_type"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_securityhub.types.tag_map

        out["Tags"] = capo_securityhub.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateProviderTenantRequest:
    out: CreateProviderTenantRequest = {}  # type: ignore[typeddict-item]
    if data.get("ProductId") is not None:
        out["product_id"] = data["ProductId"]
    if data.get("TenantData") is not None:
        import capo_securityhub.types.tenant_data_list

        out["tenant_data"] = capo_securityhub.types.tenant_data_list.deserialize_json(
            data["TenantData"]
        )
    if data.get("KmsEncryptionKeyId") is not None:
        out["kms_encryption_key_id"] = data["KmsEncryptionKeyId"]
    if data.get("EncryptionKeyType") is not None:
        import capo_securityhub.types.encryption_key_type

        out["encryption_key_type"] = (
            capo_securityhub.types.encryption_key_type.deserialize_json(
                data["EncryptionKeyType"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Tags") is not None:
        import capo_securityhub.types.tag_map

        out["tags"] = capo_securityhub.types.tag_map.deserialize_json(data["Tags"])
    return out


def redact_sensitive(value: CreateProviderTenantRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tenant_data" in value:
        import capo_securityhub.types.tenant_data_list

        out["tenant_data"] = capo_securityhub.types.tenant_data_list.redact_sensitive(
            value["tenant_data"]
        )
    return out
