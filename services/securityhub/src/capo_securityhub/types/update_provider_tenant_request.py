"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateProviderTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.client_token
    import capo_securityhub.types.encryption_key_type
    import capo_securityhub.types.kms_encryption_key_id


class UpdateProviderTenantRequest(TypedDict, closed=True):
    tenant_id: (
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    )
    """<p>The identifier of the provider tenant to update.</p>"""
    kms_encryption_key_id: NotRequired[
        "capo_securityhub.types.kms_encryption_key_id.KmsEncryptionKeyId"
    ]
    """<p>The customer managed key in Key Management Service (KMS) that Security Hub uses to encrypt the tenant data. Specify one of the following:</p> <ul> <li> <p>The key ID, for example <code>1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The key ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab</code> </p> </li> <li> <p>The alias name, for example <code>alias/ExampleAlias</code> </p> </li> <li> <p>The alias ARN, for example <code>arn:aws:kms:aa-example-1:111122223333:alias/ExampleAlias</code> </p> </li> </ul> <p>The key must be in the same Amazon Web Services Region where you call the operation. It must be an enabled symmetric encryption key (<code>SYMMETRIC_DEFAULT</code>) with the key usage <code>ENCRYPT_DECRYPT</code>. To change from an Amazon Web Services owned key to a customer managed key, you must also set <code>EncryptionKeyType</code> to <code>CUSTOMER_MANAGED_KEY</code>. If you specify neither this parameter nor <code>EncryptionKeyType</code>, the encryption settings don't change.</p>"""
    encryption_key_type: NotRequired[
        "capo_securityhub.types.encryption_key_type.EncryptionKeyType"
    ]
    """<p>The type of key that Security Hub uses to encrypt the tenant data. To change to an Amazon Web Services owned key, specify <code>AWS_OWNED_KEY</code> and don't specify <code>KmsEncryptionKeyId</code>. To change to a customer managed key, specify <code>CUSTOMER_MANAGED_KEY</code> and <code>KmsEncryptionKeyId</code>. If you specify neither this parameter nor <code>KmsEncryptionKeyId</code>, the encryption settings don't change.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProviderTenantRequest) -> dict:
    out: dict = {}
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
    return out


def deserialize_json(data: dict) -> UpdateProviderTenantRequest:
    out: UpdateProviderTenantRequest = {}  # type: ignore[typeddict-item]
    if data.get("TenantId") is not None:
        out["tenant_id"] = data["TenantId"]
    else:
        out["tenant_id"] = ""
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
    return out
