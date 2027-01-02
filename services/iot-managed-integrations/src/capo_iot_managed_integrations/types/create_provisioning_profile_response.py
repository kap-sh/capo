"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#CreateProvisioningProfileResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.claim_certificate
    import capo_iot_managed_integrations.types.claim_certificate_private_key
    import capo_iot_managed_integrations.types.provisioning_profile_arn
    import capo_iot_managed_integrations.types.provisioning_profile_id
    import capo_iot_managed_integrations.types.provisioning_profile_name
    import capo_iot_managed_integrations.types.provisioning_profile_status
    import capo_iot_managed_integrations.types.provisioning_type


class CreateProvisioningProfileResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_iot_managed_integrations.types.provisioning_profile_arn.ProvisioningProfileArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the provisioning profile.</p>"""
    name: NotRequired[
        "capo_iot_managed_integrations.types.provisioning_profile_name.ProvisioningProfileName"
    ]
    """<p>The name of the provisioning profile.</p>"""
    provisioning_type: NotRequired[
        "capo_iot_managed_integrations.types.provisioning_type.ProvisioningType"
    ]
    """<p>The type of provisioning workflow the device uses for onboarding to IoT managed integrations.</p>"""
    id: NotRequired[
        "capo_iot_managed_integrations.types.provisioning_profile_id.ProvisioningProfileId"
    ]
    """<p>The identifier of the provisioning profile.</p>"""
    status: NotRequired[
        "capo_iot_managed_integrations.types.provisioning_profile_status.ProvisioningProfileStatus"
    ]
    """<p>The status of a provisioning profile.</p>"""
    claim_certificate: NotRequired[
        "capo_iot_managed_integrations.types.claim_certificate.ClaimCertificate"
    ]
    """<p>The body of the PEM-encoded claim certificate.</p>"""
    claim_certificate_private_key: NotRequired[
        "capo_iot_managed_integrations.types.claim_certificate_private_key.ClaimCertificatePrivateKey"
    ]
    """<p>The private key of the claim certificate. This may be stored securely on the device for validating the connection endpoint with IoT managed integrations using the public key.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProvisioningProfileResponse:
    out: CreateProvisioningProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ProvisioningType") is not None:
        import capo_iot_managed_integrations.types.provisioning_type

        out["provisioning_type"] = (
            capo_iot_managed_integrations.types.provisioning_type._deserialize_json(
                data["ProvisioningType"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Status") is not None:
        import capo_iot_managed_integrations.types.provisioning_profile_status

        out["status"] = (
            capo_iot_managed_integrations.types.provisioning_profile_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("ClaimCertificate") is not None:
        out["claim_certificate"] = data["ClaimCertificate"]
    if data.get("ClaimCertificatePrivateKey") is not None:
        out["claim_certificate_private_key"] = data["ClaimCertificatePrivateKey"]
    return out


def _redact_sensitive(value: CreateProvisioningProfileResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "claim_certificate" in value:
        out["claim_certificate"] = "*** Sensitive Data Redacted ***"
    if "claim_certificate_private_key" in value:
        out["claim_certificate_private_key"] = "*** Sensitive Data Redacted ***"
    return out
