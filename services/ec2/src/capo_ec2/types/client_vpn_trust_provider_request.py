"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnTrustProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.client_vpn_device_trust_provider_type
    import capo_ec2.types.string


class ClientVpnTrustProviderRequest(TypedDict, closed=True):
    trust_provider_type: NotRequired[
        "capo_ec2.types.client_vpn_device_trust_provider_type.ClientVpnDeviceTrustProviderType"
    ]
    """<p>The type of the device trust provider. Possible values include:</p> <ul> <li> <p> <code>crowdstrike</code> - CrowdStrike device trust provider.</p> </li> <li> <p> <code>jamf</code> - Jamf device trust provider.</p> </li> <li> <p> <code>jumpcloud</code> - JumpCloud device trust provider.</p> </li> </ul>"""
    tenant_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The tenant ID associated with your device trust provider account.</p>"""
    public_signing_key_url: NotRequired["capo_ec2.types.string.String"]
    """<p>The URL of the public signing key that is used to verify the identity token issued by the device trust provider.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ClientVpnTrustProviderRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "trust_provider_type" in value:
        import capo_ec2.types.client_vpn_device_trust_provider_type

        capo_ec2.types.client_vpn_device_trust_provider_type._serialize_ec2_query(
            value["trust_provider_type"], pairs, f"{key_prefix}TrustProviderType"
        )
    if "tenant_id" in value:
        pairs.append((f"{key_prefix}TenantId", str(value["tenant_id"])))
    if "public_signing_key_url" in value:
        pairs.append(
            (f"{key_prefix}PublicSigningKeyUrl", str(value["public_signing_key_url"]))
        )
